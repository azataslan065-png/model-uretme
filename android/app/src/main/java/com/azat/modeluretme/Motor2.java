package com.azat.modeluretme;

import ai.onnxruntime.OnnxTensor;
import ai.onnxruntime.OrtEnvironment;
import ai.onnxruntime.OrtSession;
import android.app.Activity;
import android.app.ActivityManager;
import android.content.Context;
import android.util.Base64;
import android.util.Log;
import android.view.WindowManager;
import android.webkit.JavascriptInterface;
import android.webkit.WebView;
import java.io.File;
import java.io.IOException;
import java.io.InputStream;
import java.io.RandomAccessFile;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.ByteBuffer;
import java.nio.ByteOrder;
import java.nio.FloatBuffer;
import java.nio.LongBuffer;
import java.util.Arrays;
import java.util.HashMap;
import java.util.Map;
import java.util.Random;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import org.json.JSONArray;
import org.json.JSONObject;

/* Yüksek kalite fotoğraf motoru (TripoSplat, MIT). Ağ altı parçadır; bellekte her an yalnız biri durur.
   Akış, kaynak/tools/lab/motor2/kos.py ile aynıdır: göz + renk → koşul → adım × N → ağaç → nokta. */
final class Motor2 {
    private static final String KAYNAK = BuildConfig.MOTOR2;
    private static final String[] AG = { "goz_4", "renk_8", "kosul_8", "adim_4", "agac_8", "nokta_8" };
    private static final long[] MB = { 509, 132, 30, 249, 76, 257 };
    private static final int P = 4096, B = 1024;
    private static final String[] AGB = { "adim_4_b", "agac_8_b", "nokta_8_b" };   // 8192 parçalı kurulum: yalnız çizge, ağırlıklar ortak
    private int N = 4096;
    private final Activity a;
    private final WebView w;
    private final File k;
    private final ExecutorService is = Executors.newSingleThreadExecutor();
    private volatile boolean dur, mesgul;
    private volatile byte[] sonuc;
    private OrtSession.RunOptions kosu;
    private final Object kilit = new Object();
    private OrtEnvironment env;

    private static final class Kul extends Exception { Kul(String m) { super(m); } }

    Motor2(Activity a, WebView w) { this.a = a; this.w = w; k = new File(a.getFilesDir(), "motor2"); }

    @JavascriptInterface public String durum() {
        try {
            JSONObject o = new JSONObject();
            boolean h = true; long eksik = 0;
            for (int i = 0; i < AG.length; i++) if (!tam(i)) { h = false; eksik += MB[i]; }
            ActivityManager.MemoryInfo m = new ActivityManager.MemoryInfo();
            ((ActivityManager) a.getSystemService(Context.ACTIVITY_SERVICE)).getMemoryInfo(m);
            return o.put("hazir", h).put("eksik", eksik).put("mesgul", mesgul).put("cek", Motor.cekirdek()).put("ram", m.totalMem >> 20).put("bosRam", m.availMem >> 20).toString();
        } catch (Exception e) { return "{}"; }
    }
    @JavascriptInterface public void indir() {
        baslat(() -> {
            if (!k.exists() && !k.mkdirs()) throw new Kul("Motor klasörü açılamadı.");
            long top = 0, ol = 0; for (long m : MB) top += m;
            for (int i = 0; i < AG.length; i++) { for (String s : new String[]{ ".onnx", ".onnx.data" }) al(AG[i] + s, i, ol, top); ol += MB[i]; }
            bildir(new JSONObject().put("t", "indi"));
        });
    }
    /* b64: 1024×1024×3 bayt (RGB, siyah zemin). adim: 6–20. */
    @JavascriptInterface public void hesapla(String b64, int adim, int tohum) {
        baslat(() -> {
            byte[] g = Base64.decode(b64, Base64.DEFAULT);
            if (g.length != 3 * B * B) throw new Kul("Fotoğraf hazırlanamadı.");
            sonuc = null; env = OrtEnvironment.getEnvironment();
            JSONObject o = uret(g, Math.max(4, Math.min(20, adim)), tohum);
            bildir(o.put("t", "bitti"));
        });
    }
    /* agir: 8192 parça. Süre ve bellek artar; kamyon, otobüs gibi iri ve ayrıntılı nesneler için. */
    @JavascriptInterface public void hesaplaAgir(String b64, int adim, int tohum) {
        baslat(() -> {
            byte[] g = Base64.decode(b64, Base64.DEFAULT);
            if (g.length != 3 * B * B) throw new Kul("Fotoğraf hazırlanamadı.");
            for (String s : new String[]{ "adim_4_b.onnx", "adim_4_b.onnx.data", "agac_8_b.onnx", "nokta_8_b.onnx" }) al(s, -1, 0, 35);
            sonuc = null; env = OrtEnvironment.getEnvironment(); N = 8192;
            try { bildir(uret(g, Math.max(4, Math.min(20, adim)), tohum).put("t", "bitti")); } finally { N = 4096; }
        });
    }
    @JavascriptInterface public void iptal() { dur = true; synchronized (kilit) { if (kosu != null) try { kosu.setTerminate(true); } catch (Exception ignored) { } } }
    @JavascriptInterface public void sil() { is.execute(() -> { File[] l = k.listFiles(); if (l != null) for (File f : l) f.delete(); }); }
    byte[] sonucAl() { byte[] s = sonuc; sonuc = null; return s; }
    void kapat() { iptal(); is.shutdown(); }

    // ---- üretim ----
    private JSONObject uret(byte[] g, int AD, int tohum) throws Exception {
        JSONObject R = new JSONObject(); JSONArray S = new JSONArray(); long t0 = System.currentTimeMillis();
        Random r = new Random(tohum);
        final float[] O = { .485f, .456f, .406f }, D = { .229f, .224f, .225f };
        FloatBuffer x = fb(3 * B * B), y = fb(3 * B * B);
        for (int q = 0; q < 3; q++) for (int i = 0; i < B * B; i++) { float v = (g[i * 3 + q] & 255) / 255f; x.put(q * B * B + i, (v - O[q]) / D[q]); y.put(q * B * B + i, v); }
        // nesnenin ve hemen çevresinin düştüğü 16'lık kareler; siyah zeminin sekizde biri, kalanın ağırlığını taşıyarak girer
        boolean[] m = new boolean[4096], al = new boolean[4101];
        for (int i = 0; i < B * B; i++) if (Math.max(g[i * 3] & 255, Math.max(g[i * 3 + 1] & 255, g[i * 3 + 2] & 255)) > 6) m[(i / B / 16) * 64 + (i % B) / 16] = true;
        Arrays.fill(al, 0, 5, true); int n = 5;
        for (int i = 0; i < 4096; i++) { boolean v = false; for (int e = -1; e <= 1 && !v; e++) for (int f = -1; f <= 1; f++) { int X = i % 64 + f, Y = i / 64 + e; if (X >= 0 && Y >= 0 && X < 64 && Y < 64 && m[Y * 64 + X]) { v = true; break; } } if (v) { al[5 + i] = true; n++; } }
        float[] ag = new float[4101]; int ze = 4101 - n, se = 0;
        if (ze >= 8) { for (int i = 5, j = 0; i < 4101; i++) if (!al[i]) { if (j++ % 8 == 4) { ag[i] = 1; se++; } } for (int i = 5; i < 4101; i++) if (ag[i] > 0) { ag[i] = (float) Math.log((double) ze / se); al[i] = true; } n += se; }
        long[] bs = { 1, 3, B, B };
        ilerle("Fotoğraf inceleniyor", .02);
        FloatBuffer f1 = sec(tek(0, tensor("x", x, bs)), al, n, 1280); x = null; S.put(sn(t0));
        ilerle("Renkler okunuyor", .07);
        FloatBuffer f2 = sec(tek(1, tensor("x", y, bs)), al, n, 128); y = null; S.put(sn(t0));
        float lg = (float) Math.log(4101); FloatBuffer k1, k0, yn = fb(n); for (int i = 0, j = 0; i < 4101; i++) if (al[i]) yn.put(j++, ag[i]);
        try (OrtSession s = ac(2)) {
            k1 = kos(s, tensor("f1", f1, 1, n, 1280), tensor("f2", f2, 1, n, 128), tensor("yan", yn, 1, n))[0];
            FloatBuffer b = fb(1); b.put(0, lg);
            k0 = kos(s, tensor("f1", fb(1280), 1, 1, 1280), tensor("f2", fb(128), 1, 1, 128), tensor("yan", b, 1, 1))[0];
        }
        f1 = f2 = null;
        FloatBuffer z = fb(N * 16), cam = fb(5), y1 = fb(N + n + 1), y0 = fb(N + 2), t = fb(1);
        for (int i = 0; i < N * 16; i++) z.put(i, (float) r.nextGaussian());
        for (int i = 0; i < 5; i++) cam.put(i, (float) r.nextGaussian());
        y0.put(N, lg); for (int i = 0; i < n; i++) y1.put(N + i, yn.get(i));
        ilerle("Biçim ağı açılıyor", .1);
        try (OrtSession s = ac(3)) {
            for (int i = 0; i < AD; i++) {
                double A = 1 - (double) i / AD, C = 1 - (double) (i + 1) / AD; A = 3 * A / (1 + 2 * A); C = 3 * C / (1 + 2 * C);
                long ta = System.currentTimeMillis(); String kal = i == 0 ? "" : ", yaklaşık " + sure((ta - t1_) / i * (AD - i)) + " kaldı"; if (i == 0) t1_ = ta;
                t.put(0, (float) (1000 * A));
                ilerle("Biçim kuruluyor " + (i + 1) + "/" + AD + kal, .1 + .8 * i / AD);
                FloatBuffer[] p = kos(s, tensor("z", z, 1, N, 16), tensor("cam", cam, 1, 1, 5), tensor("t", t, 1), tensor("kos", k1, 1, n, 1024), tensor("yan", y1, 1, N + n + 1));
                ilerle("Biçim kuruluyor " + (i + 1) + "/" + AD + kal, .1 + .8 * (i + .6) / AD);
                FloatBuffer[] u = kos(s, tensor("z", z, 1, N, 16), tensor("cam", cam, 1, 1, 5), tensor("t", t, 1), tensor("kos", k0, 1, 1, 1024), tensor("yan", y0, 1, N + 2));
                float d = (float) (A - C);
                for (int q = 0; q < N * 16; q++) z.put(q, z.get(q) - (3 * p[0].get(q) - 2 * u[0].get(q)) * d);
                for (int q = 0; q < 5; q++) cam.put(q, cam.get(q) - (3 * p[1].get(q) - 2 * u[1].get(q)) * d);
            }
        }
        S.put(sn(t0)); k1 = k0 = null;
        ilerle("Noktalar yerleştiriliyor", .91);
        float[] nk = agac(z, r); S.put(sn(t0));
        ilerle("Yüzey ve renk çıkarılıyor", .94);
        FloatBuffer pb = fb(P * 3); for (int i = 0; i < P * 3; i++) pb.put(i, nk[i]);
        FloatBuffer h = tek(5, tensor("p", pb, 1, P, 3), tensor("z", z, 1, N, 16));
        sonuc = noktalar(h, nk); S.put(sn(t0));
        JSONArray c = new JSONArray(); for (int i = 0; i < 5; i++) c.put((double) cam.get(i));
        return R.put("kam", c).put("sure", S).put("parca", n).put("cek", Motor.cekirdek()).put("boy", sonuc.length);
    }
    private long t1_;

    private float[] agac(FloatBuffer z, Random r) throws Exception {
        int[] c = { 0, 0, 0 }; int[] K = { P };
        try (OrtSession s = ac(4)) {
            for (int lv = 1; lv <= 8; lv++) {
                int n = K.length; FloatBuffer p = fb(n * 3); float b = 1 << (lv - 1);
                for (int i = 0; i < n * 3; i++) p.put(i, (c[i] + .5f) / b);
                LongBuffer l = ByteBuffer.allocateDirect(8).order(ByteOrder.nativeOrder()).asLongBuffer(); l.put(0, 1L << lv);
                Map<String, OnnxTensor> g = new HashMap<>(tensor("p", p, 1, n, 3)); g.putAll(tensor("z", z, 1, N, 16)); g.put("l", OnnxTensor.createTensor(env, l, new long[]{ 1 }));
                FloatBuffer o = kosH(s, g)[0]; int[] yc = new int[n * 8 * 3], yk = new int[n * 8]; int say = 0;
                for (int i = 0; i < n; i++) {
                    double mx = -1e9, t = 0; double[] e = new double[8]; for (int q = 0; q < 8; q++) mx = Math.max(mx, o.get(i * 8 + q));
                    for (int q = 0; q < 8; q++) { t += Math.exp(o.get(i * 8 + q) - mx); e[q] = t; }
                    int[] a = new int[8]; double u = r.nextDouble();
                    for (int j = 0, q = 0; j < K[i]; j++) { double v = (u + j) / K[i] * t; while (q < 7 && e[q] < v) q++; a[q]++; }
                    for (int q = 0; q < 8; q++) if (a[q] > 0) { yc[say * 3] = c[i * 3] * 2 + (q & 1); yc[say * 3 + 1] = c[i * 3 + 1] * 2 + (q >> 1 & 1); yc[say * 3 + 2] = c[i * 3 + 2] * 2 + (q >> 2); yk[say++] = a[q]; }
                }
                c = Arrays.copyOf(yc, say * 3); K = Arrays.copyOf(yk, say); kontrol();
            }
        }
        float[] o = new float[P * 3]; int j = 0;
        for (int i = 0; i < K.length; i++) for (int e = 0; e < K[i]; e++, j++) for (int q = 0; q < 3; q++) o[j * 3 + q] = (c[i * 3 + q] + r.nextFloat()) / 256f;
        return o;
    }

    private static double sp(double v) { return v > 30 ? v : Math.log1p(Math.exp(v)); }
    private static double isp(double v) { return v + Math.log(-Math.expm1(-v)); }
    private static double ters(int b, int n) { double v = 0, d = 1; while (n > 0) { d *= b; v += (n % b) / d; n /= b; } return v; }
    private static byte bay(double v) { return (byte) (int) Math.max(0, Math.min(255, v)); }
    /* 32 baytlık .splat kaydı: yer, ölçü, renk+opaklık, yön (y aşağı) */
    private static byte[] noktalar(FloatBuffer h, float[] nk) {
        double[][] pe = new double[32][3];
        for (int i = 0; i < 32; i++) { double[] e = { i / 32.0, ters(2, i), ters(3, i) }; for (int q = 0; q < 3; q++) { double v = (e[q] * 2 - 1) / 1.5; pe[i][q] = .5 * Math.log((1 + v) / (1 - v)); } }
        ByteBuffer o = ByteBuffer.allocate(P * 32 * 32).order(ByteOrder.LITTLE_ENDIAN); double k = Math.sqrt(.5), io = isp(.05), is = isp(.004), lo = Math.log(.1 / .9);
        for (int i = 0; i < P; i++) for (int j = 0; j < 32; j++) {
            int b = i * 480; double f = sp(h.get(b + 448 + j) + io) * .75; double[] p = new double[3];
            for (int q = 0; q < 3; q++) p[q] = Math.tanh(h.get(b + j * 3 + q) + pe[j][q]) * f + nk[i * 3 + q] - .5;
            o.putFloat((float) p[0]).putFloat((float) -p[2]).putFloat((float) p[1]);
            for (int q = 0; q < 3; q++) { double s = sp(h.get(b + 192 + j * 3 + q) + is); o.putFloat((float) Math.sqrt(s * s + .0009 * .0009)); }
            for (int q = 0; q < 3; q++) o.put(bay((h.get(b + 96 + j * 3 + q) * .28209479 + .5) * 255));
            o.put(bay(255 / (1 + Math.exp(-(h.get(b + 416 + j) + lo)))));
            double w = h.get(b + 288 + j * 4) * .1 + 1, x = h.get(b + 289 + j * 4) * .1, y = h.get(b + 290 + j * 4) * .1, z = h.get(b + 291 + j * 4) * .1, W = k * (w - x), X = k * (x + w), Y = k * (y - z), Z = k * (z + y), l = Math.sqrt(W * W + X * X + Y * Y + Z * Z);
            for (double v : new double[]{ W, X, Y, Z }) o.put(bay(v / l * 128 + 128));
        }
        return o.array();
    }

    // ---- ağ çalıştırma ----
    private static FloatBuffer fb(int n) { return ByteBuffer.allocateDirect(n * 4).order(ByteOrder.nativeOrder()).asFloatBuffer(); }
    private Map<String, OnnxTensor> tensor(String ad, FloatBuffer b, long... s) throws Exception { b.rewind(); Map<String, OnnxTensor> m = new HashMap<>(); m.put(ad, OnnxTensor.createTensor(env, b, s)); return m; }
    private static FloatBuffer sec(FloatBuffer f, boolean[] al, int n, int d) { FloatBuffer o = fb(n * d); int j = 0; for (int i = 0; i < al.length; i++) if (al[i]) { for (int q = 0; q < d; q++) o.put(j * d + q, f.get(i * d + q)); j++; } return o; }
    @SafeVarargs private final FloatBuffer tek(int i, Map<String, OnnxTensor>... g) throws Exception { try (OrtSession s = ac(i)) { return kos(s, g)[0]; } }
    @SafeVarargs private final FloatBuffer[] kos(OrtSession s, Map<String, OnnxTensor>... g) throws Exception { Map<String, OnnxTensor> m = new HashMap<>(); for (Map<String, OnnxTensor> x : g) m.putAll(x); return kosH(s, m); }
    private FloatBuffer[] kosH(OrtSession s, Map<String, OnnxTensor> g) throws Exception {
        kontrol(); synchronized (kilit) { kosu = new OrtSession.RunOptions(); }
        try (OrtSession.Result r = s.run(g, s.getOutputNames(), kosu)) {
            FloatBuffer[] o = new FloatBuffer[r.size()];
            for (int i = 0; i < o.length; i++) { FloatBuffer f = ((OnnxTensor) r.get(i)).getFloatBuffer(); o[i] = fb(f.remaining()); o[i].put(f); o[i].rewind(); }
            return o;
        } finally { for (OnnxTensor x : g.values()) x.close(); synchronized (kilit) { kosu.close(); kosu = null; } }
    }
    private OrtSession ac(int i) throws Exception {
        kontrol();
        try (OrtSession.SessionOptions o = new OrtSession.SessionOptions()) {
            o.setIntraOpNumThreads(Motor.cekirdek()); o.setInterOpNumThreads(1); o.setExecutionMode(OrtSession.SessionOptions.ExecutionMode.SEQUENTIAL);
            o.setOptimizationLevel(OrtSession.SessionOptions.OptLevel.ALL_OPT); o.setCPUArenaAllocator(false); o.setMemoryPatternOptimization(false);
            return env.createSession(new File(k, (N == 8192 && i > 2 ? AGB[i - 3] : AG[i]) + ".onnx").getAbsolutePath(), o);
        }
    }

    // ---- ortak işler ----
    private interface Is { void yap() throws Exception; }
    private void baslat(Is f) {
        if (mesgul) { hata("Motor zaten çalışıyor. Bitmesini bekle.", ""); return; }
        mesgul = true; dur = false; ekran(true);
        is.execute(() -> {
            try { f.yap(); mesgul = false; }
            catch (Kul e) { mesgul = false; if (dur) hata("", "iptal"); else hata(e.getMessage(), ""); }
            catch (OutOfMemoryError e) { mesgul = false; hata("Telefonun belleği yetmedi. Açık uygulamaları kapatıp yeniden dene.", "bellek"); }
            catch (Throwable e) {
                mesgul = false; Log.e("Motor2", "hata", e); String m = String.valueOf(e.getMessage());
                if (dur) { hata("", "iptal"); return; }
                if (m.matches("(?is).*(protobuf|invalid model|external data|out of bounds|No such file).*")) { File[] l = k.listFiles(); if (l != null) for (File x : l) if (x.getName().endsWith(".tam")) x.delete(); hata("Motor dosyası bozuk. Yeniden dene, eksik kısmı indirilir.", kisa(m)); }
                else hata(m.matches("(?is).*(alloc|memory).*") ? "Telefonun belleği yetmedi. Açık uygulamaları kapatıp yeniden dene." : "Yüksek kalite motoru bu telefonda çalışmadı. Hızlı ayarı kullan.", kisa(m));
            } finally { if (!mesgul) ekran(false); }
        });
    }
    private boolean tam(int i) { return new File(k, AG[i] + ".onnx.tam").exists() && (i == 1 || new File(k, AG[i] + ".onnx.data.tam").exists()); }
    private void al(String ad, int i, long ol, long top) throws Exception {
        if (new File(k, ad + ".tam").exists() || i == 1 && ad.endsWith(".data")) return;   // renk ağı tek dosyadır
        File f = new File(k, ad);
        for (int deneme = 0; ; ) {
            long once = f.length();
            try {
                HttpURLConnection c = (HttpURLConnection) new URL(KAYNAK + ad).openConnection();
                c.setConnectTimeout(20000); c.setReadTimeout(30000); c.setRequestProperty("Accept-Encoding", "identity");
                if (once > 0) c.setRequestProperty("Range", "bytes=" + once + "-");
                try {
                    int kod = c.getResponseCode();
                    if (kod == 416) { String cr = c.getHeaderField("Content-Range"); if (cr != null && cr.endsWith("/" + once)) break; f.delete(); throw new IOException("aralık"); }
                    if (kod != 200 && kod != 206) throw new IOException("http " + kod);
                    long n = kod == 206 ? once : 0, t = n + c.getContentLengthLong(), son = 0;
                    if (k.getUsableSpace() < t - n + (300L << 20)) throw new Kul("Telefonda yeterli boş alan yok. En az 2 GB yer açıp yeniden dene.");
                    try (InputStream g = c.getInputStream(); RandomAccessFile o = new RandomAccessFile(f, "rw")) {
                        o.setLength(n); o.seek(n); byte[] b = new byte[1 << 16];
                        for (int r; (r = g.read(b)) > 0; ) { kontrol(); o.write(b, 0, r); n += r; deneme = 0; long z = System.currentTimeMillis(); if (z - son > 300) { son = z; long y = Math.min(top, ol + (n >> 20)); ilerle("Yüksek kalite motoru indiriliyor: " + y + " / " + top + " MB", (double) y / top); } }
                    }
                    if (t > 0 && n < t) throw new IOException("eksik");
                    break;
                } finally { c.disconnect(); }
            } catch (IOException e) { kontrol(); if (++deneme > 4) throw new Kul("Motor indirilemedi. Bağlantını kontrol et; kaldığı yerden sürer."); Thread.sleep(1200L * deneme); }
        }
        if (!new File(k, ad + ".tam").createNewFile()) throw new Kul("Motor dosyası kaydedilemedi.");
    }
    private void kontrol() throws Kul { if (dur) throw new Kul("iptal"); }
    private static double sn(long t) { return (System.currentTimeMillis() - t) / 1000.0; }
    private static String sure(long ms) { long s = ms / 1000; return s >= 90 ? Math.round(s / 60.0) + " dk" : s + " sn"; }
    private void ekran(boolean acik) { a.runOnUiThread(() -> { if (acik) a.getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON); else a.getWindow().clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON); }); }
    private void ilerle(String m, double v) { try { bildir(new JSONObject().put("t", "is").put("m", m).put("v", v)); } catch (Exception ignored) { } }
    private void hata(String m, String ayr) { try { bildir(new JSONObject().put("t", "hata").put("kul", m).put("ayr", ayr)); } catch (Exception ignored) { } }
    private void bildir(JSONObject o) { a.runOnUiThread(() -> { try { w.evaluateJavascript("window.__motor2&&window.__motor2(" + o + ")", null); } catch (Exception ignored) { } }); }
    private static String kisa(String m) { m = m == null ? "" : m.replaceAll("\\s+", " "); return m.substring(0, Math.min(140, m.length())); }
}
