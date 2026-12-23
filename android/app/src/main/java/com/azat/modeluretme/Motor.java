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
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.io.RandomAccessFile;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.ByteBuffer;
import java.nio.ByteOrder;
import java.nio.FloatBuffer;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import org.json.JSONObject;

/* Fotoğraftan 3B motorunun ağır kısmı: TripoSR ağı telefonun kendi işlemcisinde, bütün hızlı çekirdeklerle çalışır.
   Sayfa yalnız görüntüyü verir, sonucu "motor-sonuc" adresinden alır (bkz. Ana.ver). Dosyalar uygulamanın özel klasöründedir. */
final class Motor {
    private static final String KAYNAK = "https://huggingface.co/cgb/triposr-onnx-webgpu/resolve/main/";
    private static final String AG = "triplane_q8.onnx", VERI = "triplane_q8.onnx.data", BOL = "triplane_bol.onnx";
    private final Activity a;
    private final WebView w;
    private final File k;
    private final ExecutorService is = Executors.newSingleThreadExecutor();
    private volatile boolean dur, mesgul;
    private volatile byte[] sonuc;
    private OrtSession oturum;
    private OrtSession.RunOptions kosu;
    private final Object kilit = new Object();

    private static final class Kul extends Exception { Kul(String m) { super(m); } }

    Motor(Activity a, WebView w) { this.a = a; this.w = w; k = new File(a.getFilesDir(), "motor"); }

    // ---- sayfanın çağırdıkları ----
    @JavascriptInterface public String durum() {
        try {
            JSONObject o = new JSONObject();
            o.put("hazir", tam(AG) && tam(VERI)).put("bol", new File(k, BOL).exists()).put("cek", cekirdek()).put("mesgul", mesgul);
            ActivityManager.MemoryInfo m = new ActivityManager.MemoryInfo();
            ((ActivityManager) a.getSystemService(Context.ACTIVITY_SERVICE)).getMemoryInfo(m);
            return o.put("ram", m.totalMem >> 20).put("bosRam", m.availMem >> 20).toString();
        } catch (Exception e) { return "{}"; }
    }

    @JavascriptInterface public void indir() {
        baslat(() -> {
            if (!k.exists() && !k.mkdirs()) throw new Kul("Motor klasörü açılamadı.");
            al(AG, 0, .01);
            al(VERI, .01, .99);
            bildir(new JSONObject().put("t", "indi"));
        });
    }

    /* Belleği azaltmak için sayfanın böldüğü ağ. Boş gelirse asıl ağ kullanılır. */
    @JavascriptInterface public boolean bolunmus(String b64) {
        if (b64 == null || b64.isEmpty()) return false;
        try {
            File g = new File(k, BOL + ".yeni");
            try (OutputStream o = new FileOutputStream(g)) { o.write(Base64.decode(b64, Base64.DEFAULT)); }
            return g.renameTo(new File(k, BOL));
        } catch (Exception e) { return false; }
    }

    @JavascriptInterface public void hesapla(String b64) {
        baslat(() -> {
            byte[] g = Base64.decode(b64, Base64.DEFAULT);
            if (g.length != 3 * 512 * 512 * 4) throw new Kul("Fotoğraf hazırlanamadı.");
            FloatBuffer giris = tampon(g);
            sonuc = null;
            long t0 = System.currentTimeMillis();
            OrtEnvironment env = OrtEnvironment.getEnvironment();
            int c = cekirdek();
            String not = "";
            if (oturum == null) {
                ilerle("Motor başlatılıyor (" + c + " çekirdek)", .47);
                File b = new File(k, BOL);
                try { oturum = ac(env, b.exists() ? b : new File(k, AG), c); }
                catch (Exception e) {
                    if (!b.exists()) throw e;
                    Log.w("Motor", "bölünmüş ağ açılmadı", e);
                    not = "bölünmüş ağ açılmadı"; b.delete();
                    oturum = ac(env, new File(k, AG), c);
                }
            }
            kontrol();
            long t1 = System.currentTimeMillis();
            ilerle("Fotoğraf inceleniyor (" + c + " çekirdek, sayfayı açık tut)", .52);
            synchronized (kilit) { kosu = new OrtSession.RunOptions(); }
            try (OnnxTensor x = OnnxTensor.createTensor(env, giris, new long[]{ 1, 3, 512, 512 });
                 OrtSession.Result r = oturum.run(Collections.singletonMap("image", x), Collections.singleton("triplane"), kosu)) {
                FloatBuffer f = ((OnnxTensor) r.get(0)).getFloatBuffer();
                ByteBuffer o = ByteBuffer.allocate(f.remaining() * 4).order(ByteOrder.LITTLE_ENDIAN);
                o.asFloatBuffer().put(f);
                sonuc = o.array();
            } finally { synchronized (kilit) { kosu.close(); kosu = null; } }
            kontrol();
            long t2 = System.currentTimeMillis();
            bildir(new JSONObject().put("t", "bitti").put("yuk", t1 - t0).put("hesap", t2 - t1).put("cek", c).put("boy", sonuc.length).put("not", not));
        });
    }

    @JavascriptInterface public void iptal() {
        dur = true;
        synchronized (kilit) { if (kosu != null) try { kosu.setTerminate(true); } catch (Exception ignored) { } }
    }

    @JavascriptInterface public void sil() {
        is.execute(() -> { birak(); File[] l = k.listFiles(); if (l != null) for (File f : l) f.delete(); });
    }

    // ---- sayfaya verilen dosyalar ----
    byte[] sonucAl() { byte[] s = sonuc; sonuc = null; return s; }
    File ag() { return new File(k, AG); }

    void hafifle() { if (!mesgul) is.execute(this::birak); }
    void kapat() { iptal(); is.execute(this::birak); is.shutdown(); }

    // ---- iç işler ----
    private interface Is { void yap() throws Exception; }

    private void baslat(Is f) {
        if (mesgul) { hata("Motor zaten çalışıyor. Bitmesini bekle.", ""); return; }
        mesgul = true; dur = false;
        ekran(true);
        is.execute(() -> {
            try { f.yap(); mesgul = false; }
            catch (Kul e) { mesgul = false; if (dur) hata("", "iptal"); else hata(e.getMessage(), ""); }
            catch (OutOfMemoryError e) { mesgul = false; birak(); hata("Telefonun belleği yetmedi. Açık uygulamaları kapatıp yeniden dene.", "bellek"); }
            catch (Throwable e) {
                mesgul = false;
                Log.e("Motor", "hata", e);
                String m = String.valueOf(e.getMessage());
                if (dur) { hata("", "iptal"); return; }
                birak();
                if (m.matches("(?is).*(protobuf|invalid model|external data|out of bounds|No such file).*")) { new File(k, AG + ".tam").delete(); new File(k, VERI + ".tam").delete(); new File(k, BOL).delete(); hata("Motor dosyası bozuk. Yeniden dene, eksik kısmı indirilir.", kisa(m)); }
                else hata(m.matches("(?is).*(alloc|memory).*") ? "Telefonun belleği yetmedi. Açık uygulamaları kapatıp yeniden dene." : "Motor bu telefonda çalışmadı.", kisa(m));
            } finally { if (!mesgul) ekran(false); }
        });
    }

    private static FloatBuffer tampon(byte[] g) {
        ByteBuffer b = ByteBuffer.allocateDirect(g.length).order(ByteOrder.nativeOrder());
        b.asFloatBuffer().put(ByteBuffer.wrap(g).order(ByteOrder.LITTLE_ENDIAN).asFloatBuffer());
        return b.asFloatBuffer();
    }

    private static OrtSession ac(OrtEnvironment env, File f, int c) throws Exception {
        try (OrtSession.SessionOptions o = new OrtSession.SessionOptions()) {
            o.setIntraOpNumThreads(c);
            o.setInterOpNumThreads(1);
            o.setExecutionMode(OrtSession.SessionOptions.ExecutionMode.SEQUENTIAL);
            o.setOptimizationLevel(OrtSession.SessionOptions.OptLevel.ALL_OPT);
            o.setCPUArenaAllocator(false);
            o.setMemoryPatternOptimization(false);
            return env.createSession(f.getAbsolutePath(), o);
        }
    }

    private void birak() { if (oturum != null) { try { oturum.close(); } catch (Exception ignored) { } oturum = null; } }
    private void kontrol() throws Kul { if (dur) throw new Kul("iptal"); }
    private boolean tam(String ad) { return new File(k, ad + ".tam").exists() && new File(k, ad).length() > 0; }

    /* Yavaş (enerji tasarruflu) çekirdekleri saymaz: onlar hesabı bekletir. */
    static int cekirdek() {
        int n = Runtime.getRuntime().availableProcessors();
        List<Long> h = new ArrayList<>();
        for (int i = 0; i < n; i++) try (java.io.BufferedReader r = new java.io.BufferedReader(new java.io.FileReader("/sys/devices/system/cpu/cpu" + i + "/cpufreq/cpuinfo_max_freq"))) { h.add(Long.parseLong(r.readLine().trim())); } catch (Exception ignored) { }
        if (h.size() < n || h.isEmpty()) return Math.max(1, Math.min(4, n));
        long en = Collections.max(h), az = Collections.min(h);
        int c = 0;
        for (long x : h) if (x > az || en == az) c++;
        return Math.max(2, Math.min(6, c));
    }

    private void al(String ad, double bas, double pay) throws Exception {
        if (tam(ad)) return;
        File f = new File(k, ad);
        for (int deneme = 0; ; ) {
            long once = f.length();
            try {
                HttpURLConnection c = (HttpURLConnection) new URL(KAYNAK + ad).openConnection();
                c.setConnectTimeout(20000); c.setReadTimeout(30000);
                c.setRequestProperty("Accept-Encoding", "identity");
                if (once > 0) c.setRequestProperty("Range", "bytes=" + once + "-");
                try {
                    int kod = c.getResponseCode();
                    if (kod == 416) { String cr = c.getHeaderField("Content-Range"); if (cr != null && cr.endsWith("/" + once)) break; f.delete(); throw new IOException("aralık"); }
                    if (kod != 200 && kod != 206) throw new IOException("http " + kod);
                    long n = kod == 206 ? once : 0, top = n + c.getContentLengthLong(), son = 0;
                    if (c.getContentLengthLong() > 0 && k.getUsableSpace() < top - n + (200L << 20)) throw new Kul("Telefonda yeterli boş alan yok. En az 1 GB yer açıp yeniden dene.");
                    try (InputStream i = c.getInputStream(); RandomAccessFile o = new RandomAccessFile(f, "rw")) {
                        o.setLength(n); o.seek(n);
                        byte[] b = new byte[1 << 16];
                        for (int r; (r = i.read(b)) > 0; ) {
                            kontrol();
                            o.write(b, 0, r); n += r; deneme = 0;
                            long z = System.currentTimeMillis();
                            if (z - son > 300 && top > 0) { son = z; ilerle("Motor indiriliyor: " + (n >> 20) + " / " + (top >> 20) + " MB", .45 * (bas + pay * n / top)); }
                        }
                    }
                    if (top > 0 && n < top) throw new IOException("eksik");
                    break;
                } finally { c.disconnect(); }
            } catch (IOException e) {
                kontrol();
                if (++deneme > 4) throw new Kul("Motor indirilemedi. Bağlantını kontrol et; kaldığı yerden sürer.");
                Thread.sleep(1200L * deneme);
            }
        }
        if (!new File(k, ad + ".tam").createNewFile() && !tam(ad)) throw new Kul("Motor dosyası kaydedilemedi.");
    }

    private void ekran(boolean acik) {
        a.runOnUiThread(() -> { if (acik) a.getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON); else a.getWindow().clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON); });
    }
    private void ilerle(String m, double v) { try { bildir(new JSONObject().put("t", "is").put("m", m).put("v", v)); } catch (Exception ignored) { } }
    private void hata(String m, String ayr) { try { bildir(new JSONObject().put("t", "hata").put("kul", m).put("ayr", ayr)); } catch (Exception ignored) { } }
    private void bildir(JSONObject o) { a.runOnUiThread(() -> { try { w.evaluateJavascript("window.__motor&&window.__motor(" + o + ")", null); } catch (Exception ignored) { } }); }
    private static String kisa(String m) { return m == null ? "" : m.replaceAll("\\s+", " ").substring(0, Math.min(140, m.replaceAll("\\s+", " ").length())); }
}
