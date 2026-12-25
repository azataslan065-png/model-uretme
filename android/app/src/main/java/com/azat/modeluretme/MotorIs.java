package com.azat.modeluretme;

import ai.onnxruntime.OnnxTensor;
import ai.onnxruntime.OrtEnvironment;
import ai.onnxruntime.OrtSession;
import android.app.ActivityManager;
import android.app.ApplicationExitInfo;
import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.app.Service;
import android.content.Context;
import android.content.Intent;
import android.content.pm.ServiceInfo;
import android.os.Binder;
import android.os.Build;
import android.os.IBinder;
import android.os.PowerManager;
import android.os.Process;
import android.util.Log;
import java.io.File;
import java.io.FileInputStream;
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
import java.nio.LongBuffer;
import java.nio.charset.StandardCharsets;
import java.util.Arrays;
import java.util.HashMap;
import java.util.Map;
import java.util.Random;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import org.json.JSONArray;
import org.json.JSONObject;

/* Yüksek kalite fotoğraf motorunun hesabı (TripoSplat, MIT). Uygulamadan AYRI bir süreçte, ön plan hizmeti olarak çalışır:
   telefon bu süreci kapatsa bile uygulama açık kalır ve iş, diske yazılan son aşamadan sürer (bkz. Motor2: sayfayla konuşan taraf).
   Ağ dokuz parçadır; bellekte her an yalnız biri durur. Akış kaynak/tools/lab/motor2/kos.py ile aynıdır. Çizgeler APK'da, ağırlıklar indirilir. */
public class MotorIs extends Service {
    private static final String KAYNAK = BuildConfig.MOTOR2;
    static final String[] VERI = { "goz_4.onnx.data", "renk_8.onnx", "kosul_8.onnx.data", "adim_4.onnx.data", "agac_8.onnx.data", "nokta_8.onnx.data" };
    static final long[] MB = { 509, 132, 30, 249, 76, 257 };
    private static final String[] CIZGE = { "goz1", "goz2", "goz3", "goz4", "renk", "kosul", "adim", "adim_b", "agac", "agac_b", "nokta", "nokta_b" };
    private static final int P = 8192, B = 1024, BILDIRIM = 71;
    static final int BITTI = 72, EN_COK = 6;
    private int N = 4096, seviye = 0;
    private File k, j;
    private final ExecutorService is = Executors.newSingleThreadExecutor();
    private volatile boolean dur, mesgul, sonSoz;   // sonSoz: işin sonucu bildirildi, süreç kapanmak üzere
    private String sirada;
    private int sonNo;
    private static int yasayan;
    private OrtSession.RunOptions kosu;
    private final Object kilit = new Object();
    private OrtEnvironment env;
    private PowerManager.WakeLock uyan;
    private long sonBildirim;

    static final class Kul extends Exception { Kul(String m) { super(m); } }

    static File kok(Context c) { return new File(c.getFilesDir(), "motor2"); }
    static File isk(Context c) { return new File(kok(c), "is"); }
    static boolean tam(File k, int i) { return new File(k, VERI[i] + ".tam").exists() && (i != 1 || new File(k, VERI[1]).exists() || new File(k, "renk_d.onnx.data.tam").exists()); }
    static String metin(File f) { try (FileInputStream i = new FileInputStream(f)) { byte[] b = new byte[(int) f.length()]; int n = 0, r; while (n < b.length && (r = i.read(b, n, b.length - n)) > 0) n += r; return new String(b, 0, n, StandardCharsets.UTF_8); } catch (Exception e) { return null; } }
    /* yarım dosya kalmasın: önce yanına yazılır, sonra adı değişir */
    static void koy(File f, byte[] b) throws IOException { File g = new File(f.getPath() + ".g"); try (FileOutputStream o = new FileOutputStream(g)) { o.write(b); } if (!g.renameTo(f)) throw new IOException("kayıt"); }

    @Override public void onCreate() {
        super.onCreate(); yasayan++; k = kok(this); j = isk(this); j.mkdirs();
        if (Build.VERSION.SDK_INT >= 26) { NotificationChannel c = new NotificationChannel("motor", "Model üretimi", NotificationManager.IMPORTANCE_LOW); c.setShowBadge(false); ((NotificationManager) getSystemService(NOTIFICATION_SERVICE)).createNotificationChannel(c); }
        Thread t = new Thread(() -> { while (true) { if (mesgul) try { File h = new File(j, "kalp"); if (!h.exists()) h.createNewFile(); h.setLastModified(System.currentTimeMillis()); } catch (Exception ignored) { } try { Thread.sleep(1500); } catch (InterruptedException e) { return; } } });
        t.setDaemon(true); t.start();
    }
    @Override public IBinder onBind(Intent i) { return new Binder(); }
    @Override public int onStartCommand(Intent i, int f, int no) {
        sonNo = no; String ne = i == null ? "" : String.valueOf(i.getStringExtra("ne"));
        if (ne.equals("iptal")) { dur = true; synchronized (kilit) { if (kosu != null) try { kosu.setTerminate(true); } catch (Exception ignored) { } } sirada = null; if (!mesgul) son(); return START_NOT_STICKY; }
        try { Notification b = bildirim("Hazırlanıyor", 0); if (Build.VERSION.SDK_INT >= 34) startForeground(BILDIRIM, b, ServiceInfo.FOREGROUND_SERVICE_TYPE_SPECIAL_USE); else startForeground(BILDIRIM, b); } catch (Exception e) { Log.w("Motor2", "ön plan", e); }
        synchronized (this) { if (mesgul) { if (sonSoz) sirada = ne; return START_NOT_STICKY; } mesgul = true; sonSoz = false; dur = false; }
        try { uyan = ((PowerManager) getSystemService(POWER_SERVICE)).newWakeLock(PowerManager.PARTIAL_WAKE_LOCK, "model:uretim"); uyan.setReferenceCounted(false); uyan.acquire(3L * 3600000); } catch (Exception ignored) { }
        is.execute(() -> { for (String n = ne; n != null; ) { calis(n); synchronized (this) { n = sirada; sirada = null; if (n == null) mesgul = false; else { sonSoz = false; dur = false; } } } new File(j, "kalp").delete(); try { uyan.release(); } catch (Exception ignored) { } son(); });
        return START_NOT_STICKY;
    }
    private void son() { try { if (Build.VERSION.SDK_INT >= 24) stopForeground(STOP_FOREGROUND_REMOVE); } catch (Exception ignored) { } stopSelf(sonNo); }
    /* süreç kapanınca kullandığı bellek hemen geri verilir */
    @Override public void onDestroy() { super.onDestroy(); yasayan--; is.shutdown(); new android.os.Handler(android.os.Looper.getMainLooper()).postDelayed(() -> { if (yasayan == 0) Process.killProcess(Process.myPid()); }, 1200); }

    private void calis(String ne) {
        try {
            if (ne.equals("indir")) { indir(); bildir(new JSONObject().put("t", "indi")); }
            else {
                String m = metin(new File(j, "istek.json")); if (m == null || new File(j, "bitti.json").exists()) return;   // iş bırakılmış ya da zaten bitmiş
                JSONObject q = new JSONObject(m);
                onceki(q);
                N = q.getInt("n"); hazirla(N == 8192); env = OrtEnvironment.getEnvironment();
                byte[] g = new byte[3 * B * B]; try (RandomAccessFile r = new RandomAccessFile(new File(j, "foto.rgb"), "r")) { r.readFully(g); }
                JSONObject o = uret(g, q.getInt("adim"), q.getInt("tohum")).put("t", "bitti");
                koy(new File(j, "bitti.json"), o.toString().getBytes(StandardCharsets.UTF_8)); new File(j, "asama.json").delete(); bildir(o); bittiBildir();
            }
        }
        catch (Kul e) { new File(j, "asama.json").delete(); if (dur) hata("", "iptal"); else hata(e.getMessage(), ""); }
        catch (OutOfMemoryError e) { hata("Telefonun belleği yetmedi. Açık uygulamaları kapatıp yeniden dene; kaldığı yerden sürer.", "bellek"); }
        catch (Throwable e) {
            Log.e("Motor2", "hata", e); String m = String.valueOf(e.getMessage()); new File(j, "asama.json").delete();
            if (dur) { hata("", "iptal"); return; }
            if (m.matches("(?is).*(protobuf|invalid model|external data|out of bounds|No such file|file size).*")) { File[] l = k.listFiles(); if (l != null) for (File x : l) if (x.getName().endsWith(".tam") || x.getName().equals("cizge.v")) x.delete(); hata("Motor dosyası bozuk. Yeniden dene, eksik kısmı indirilir.", kisa(m)); }
            else hata(m.matches("(?is).*(alloc|memory).*") ? "Telefonun belleği yetmedi. Açık uygulamaları kapatıp yeniden dene; kaldığı yerden sürer." : "Yüksek kalite motoru bu telefonda çalışmadı. Hızlı ayarı kullan.", kisa(m));
        }
    }

    // ---- kapanma kaydı ----
    /* Önceki süreç bir aşamanın ortasında kapandıysa asama.json durur. Nedeni telefondan okunur: komut ya da işlemci hatasıysa daha sade bir hesapla sürer. */
    private void onceki(JSONObject q) throws Exception {
        String s = metin(new File(j, "asama.json")); seviye = q.optInt("seviye");
        if (s == null) return;
        JSONObject a = new JSONObject(s); String[] n = neden(this, ":motor", a.optLong("z")); int say = a.getString("yer").equals(q.optString("olumYer")) ? q.optInt("olum") + 1 : 1;
        if (n[0].equals("cokme")) seviye = Math.min(3, seviye + 1);
        q.put("olum", say).put("olumYer", a.getString("yer")).put("seviye", seviye).put("neden", n[1]);
        koy(new File(j, "istek.json"), q.toString().getBytes(StandardCharsets.UTF_8));
        Log.w("Motor2", "önceki süreç kapandı: " + a.getString("yer") + " · " + n[1] + " · sayı " + say + " · seviye " + seviye);
        if (say >= EN_COK) { q.put("olum", 0); koy(new File(j, "istek.json"), q.toString().getBytes(StandardCharsets.UTF_8)); throw new Kul("Telefon motoru aynı yerde " + say + " kez kapattı (" + a.getString("yer") + "). Neden: " + n[1] + ". Açık uygulamaları kapatıp yeniden dene; kaldığı yerden sürer."); }
        if (n[0].equals("bellek")) for (int i = 0; i < 5; i++) { kontrol(); bildir(new JSONObject().put("t", "is").put("m", "Bellek boşalması bekleniyor").put("v", a.optDouble("v", .02))); Thread.sleep(1000); }
    }
    /* [tür, açıklama] */
    static String[] neden(Context c, String surec, long sonra) {
        if (Build.VERSION.SDK_INT < 30) return new String[]{ "bilinmiyor", "telefon nedenini bildirmiyor" };
        try {
            for (ApplicationExitInfo e : ((ActivityManager) c.getSystemService(Context.ACTIVITY_SERVICE)).getHistoricalProcessExitReasons(null, 0, 12)) {
                boolean ana = !e.getProcessName().contains(":"); if (surec.isEmpty() ? !ana : !e.getProcessName().endsWith(surec)) continue;
                if (e.getTimestamp() < sonra) break;
                String b = " (" + (e.getRss() >> 10) + " MB)"; int s = e.getStatus();
                switch (e.getReason()) {
                    case ApplicationExitInfo.REASON_LOW_MEMORY: return new String[]{ "bellek", "telefonun belleği doldu" + b };
                    case ApplicationExitInfo.REASON_SIGNALED: return s == 9 ? new String[]{ "bellek", "telefon süreci kapattı" + b } : new String[]{ "cokme", "işlemci hatası, sinyal " + s + b };
                    case ApplicationExitInfo.REASON_CRASH_NATIVE: return new String[]{ "cokme", "işlemci hatası, sinyal " + s + b };
                    case ApplicationExitInfo.REASON_CRASH: return new String[]{ "cokme", "uygulama hatası" + b };
                    case ApplicationExitInfo.REASON_ANR: return new String[]{ "diger", "uygulama yanıt vermedi" + b };
                    case ApplicationExitInfo.REASON_EXCESSIVE_RESOURCE_USAGE: return new String[]{ "diger", "telefon çok kaynak kullandığı için kapattı" + b };
                    case ApplicationExitInfo.REASON_USER_REQUESTED: case ApplicationExitInfo.REASON_USER_STOPPED: return new String[]{ "kullanici", "uygulama elle kapatıldı" };
                    case ApplicationExitInfo.REASON_EXIT_SELF: return new String[]{ "kendi", "" };
                    default: return new String[]{ "diger", "telefon kapattı, kod " + e.getReason() + b };
                }
            }
        } catch (Exception ignored) { }
        return new String[]{ "bilinmiyor", "nedeni okunamadı" };
    }
    private void asama(String yer, String m, double v) throws Exception { kontrol(); koy(new File(j, "asama.json"), new JSONObject().put("yer", yer).put("v", v).put("z", System.currentTimeMillis()).toString().getBytes(StandardCharsets.UTF_8)); ilerle(m, v); }

    // ---- aşama kayıtları ----
    private FloatBuffer oku(String ad) { File f = new File(j, "k_" + ad); if (!f.exists()) return null; try (RandomAccessFile r = new RandomAccessFile(f, "r")) { ByteBuffer b = ByteBuffer.allocateDirect((int) f.length()).order(ByteOrder.nativeOrder()); while (b.hasRemaining()) if (r.getChannel().read(b) < 0) return null; b.rewind(); return b.asFloatBuffer(); } catch (IOException e) { return null; } }
    private void yaz(String ad, FloatBuffer f) throws Exception { f.rewind(); byte[] b = new byte[f.remaining() * 4]; ByteBuffer.wrap(b).order(ByteOrder.nativeOrder()).asFloatBuffer().put(f); f.rewind(); koy(new File(j, "k_" + ad), b); }
    private void sil(String ad) { new File(j, "k_" + ad).delete(); }
    private void dosyaYaz(String ad, byte[] b) throws Exception { koy(new File(j, ad), b); }
    private void adimYaz(long ms) { try { koy(new File(k, "adim_" + N + ".sn"), String.valueOf(ms).getBytes(StandardCharsets.UTF_8)); } catch (Exception ignored) { } }
    private long eskiAdim() { try { return Long.parseLong(metin(new File(k, "adim_" + N + ".sn")).trim()); } catch (Exception e) { return 0; } }

    // ---- üretim ----
    private JSONObject uret(byte[] g, int AD, int tohum) throws Exception {
        JSONObject R = new JSONObject(); JSONArray S = new JSONArray(); long t0 = System.currentTimeMillis();
        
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
        FloatBuffer f1 = null, f2 = null, k1 = oku("k1"), k0 = oku("k0");
        if (k1 == null || k0 == null) {
            f1 = oku("f1");
            if (f1 == null) {   // göz ağı dört parçada; her parçadan sonra kayıt
                for (int i = 1; i <= 4; i++) {
                    FloatBuffer o = oku("g" + i);
                    if (o == null) { asama("göz " + i, "Fotoğraf inceleniyor", .02 + .012 * (i - 1)); o = tek("goz" + i, i == 1 ? tensor("x", x, bs) : tensor("x", x, 1, 4101, 1280)); yaz("g" + i, o); sil("g" + (i - 1)); }
                    x = o;
                }
                f1 = sec(x, al, n, 1280); yaz("f1", f1); sil("g4");
            }
            x = null; S.put(sn(t0)); f2 = oku("f2");
            if (f2 == null) { asama("renk", "Renkler okunuyor", .07); f2 = sec(tek("renk", tensor("x", y, bs)), al, n, 128); yaz("f2", f2); }
            S.put(sn(t0));
        }
        x = y = null;
        float lg = (float) Math.log(4101); FloatBuffer yn = fb(n); for (int i = 0, j = 0; i < 4101; i++) if (al[i]) yn.put(j++, ag[i]);
        if (k1 == null || k0 == null) { asama("koşul", "Ayrıntılar toplanıyor", .09); try (OrtSession s = ac("kosul")) {
            k1 = kos(s, tensor("f1", f1, 1, n, 1280), tensor("f2", f2, 1, n, 128), tensor("yan", yn, 1, n))[0];
            FloatBuffer b = fb(1); b.put(0, lg);
            k0 = kos(s, tensor("f1", fb(1280), 1, 1, 1280), tensor("f2", fb(128), 1, 1, 128), tensor("yan", b, 1, 1))[0];
        } yaz("k1", k1); yaz("k0", k0); sil("f1"); sil("f2"); }
        f1 = f2 = null;
        FloatBuffer z = fb(N * 16), cam = fb(5), y1 = fb(N + n + 1), y0 = fb(N + 2), t = fb(1);
        Random r = new Random(tohum);
        for (int i = 0; i < N * 16; i++) z.put(i, (float) r.nextGaussian());
        for (int i = 0; i < 5; i++) cam.put(i, (float) r.nextGaussian());
        int bas = 0; FloatBuffer ks = oku("z");   // son biten adım: [adım no, kamera 5, z]
        if (ks != null && ks.remaining() == N * 16 + 6) { bas = (int) ks.get(0); for (int i = 0; i < 5; i++) cam.put(i, ks.get(1 + i)); for (int i = 0; i < N * 16; i++) z.put(i, ks.get(6 + i)); }
        y0.put(N, lg); for (int i = 0; i < n; i++) y1.put(N + i, yn.get(i));
        if (bas < AD) { asama("adım " + (bas + 1), "Biçim ağı açılıyor", .1 + .8 * bas / AD); try (OrtSession s = ac(N == 8192 ? "adim_b" : "adim")) {
            for (int i = bas; i < AD; i++) {
                double A = 1 - (double) i / AD, C = 1 - (double) (i + 1) / AD; A = 3 * A / (1 + 2 * A); C = 3 * C / (1 + 2 * C);
                long ta = System.currentTimeMillis(); if (i == bas) t1_ = ta; long bir = i > bas ? (ta - t1_) / (i - bas) : eskiAdim(); String kal = bir > 0 ? ", yaklaşık " + sure(bir * (AD - i)) + " kaldı" : "";
                t.put(0, (float) (1000 * A));
                asama("adım " + (i + 1), "Biçim kuruluyor " + (i + 1) + "/" + AD + kal, .1 + .8 * i / AD);
                FloatBuffer[] p = kos(s, tensor("z", z, 1, N, 16), tensor("cam", cam, 1, 1, 5), tensor("t", t, 1), tensor("kos", k1, 1, n, 1024), tensor("yan", y1, 1, N + n + 1));
                ilerle("Biçim kuruluyor " + (i + 1) + "/" + AD + kal, .1 + .8 * (i + .6) / AD);
                FloatBuffer[] u = kos(s, tensor("z", z, 1, N, 16), tensor("cam", cam, 1, 1, 5), tensor("t", t, 1), tensor("kos", k0, 1, 1, 1024), tensor("yan", y0, 1, N + 2));
                float d = (float) (A - C);
                for (int q = 0; q < N * 16; q++) z.put(q, z.get(q) - (3 * p[0].get(q) - 2 * u[0].get(q)) * d);
                for (int q = 0; q < 5; q++) cam.put(q, cam.get(q) - (3 * p[1].get(q) - 2 * u[1].get(q)) * d);
                FloatBuffer kz = fb(N * 16 + 6); kz.put(0, i + 1); for (int q = 0; q < 5; q++) kz.put(1 + q, cam.get(q)); for (int q = 0; q < N * 16; q++) kz.put(6 + q, z.get(q)); yaz("z", kz); adimYaz(System.currentTimeMillis() - ta);
            }
        } }
        S.put(sn(t0)); k1 = k0 = null;
        FloatBuffer pb = oku("nk"); float[] nk;
        if (pb == null) { asama("ağaç", "Noktalar yerleştiriliyor", .91); nk = agac(z, new Random(tohum + 1)); pb = fb(P * 3); for (int i = 0; i < P * 3; i++) pb.put(i, nk[i]); yaz("nk", pb); }
        else { nk = new float[P * 3]; for (int i = 0; i < P * 3; i++) nk[i] = pb.get(i); }
        S.put(sn(t0));
        asama("nokta", "Yüzey ve renk çıkarılıyor", .94);
        FloatBuffer h = tek(N == 8192 ? "nokta_b" : "nokta", tensor("p", pb, 1, P, 3), tensor("z", z, 1, N, 16));
        byte[] sonuc = noktalar(h, nk); dosyaYaz("sonuc.splat", sonuc); S.put(sn(t0));
        JSONArray c = new JSONArray(); for (int i = 0; i < 5; i++) c.put((double) cam.get(i));
        return R.put("kam", c).put("sure", S).put("parca", n).put("cek", Motor.cekirdek()).put("boy", sonuc.length);
    }
    private long t1_;

    private float[] agac(FloatBuffer z, Random r) throws Exception {
        int[] c = { 0, 0, 0 }; int[] K = { P };
        try (OrtSession s = ac(N == 8192 ? "agac_b" : "agac")) {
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
    @SafeVarargs private final FloatBuffer tek(String i, Map<String, OnnxTensor>... g) throws Exception { try (OrtSession s = ac(i)) { return kos(s, g)[0]; } }
    @SafeVarargs private final FloatBuffer[] kos(OrtSession s, Map<String, OnnxTensor>... g) throws Exception { Map<String, OnnxTensor> m = new HashMap<>(); for (Map<String, OnnxTensor> x : g) m.putAll(x); return kosH(s, m); }
    private FloatBuffer[] kosH(OrtSession s, Map<String, OnnxTensor> g) throws Exception {
        kontrol(); synchronized (kilit) { kosu = new OrtSession.RunOptions(); }
        try (OrtSession.Result r = s.run(g, s.getOutputNames(), kosu)) {
            FloatBuffer[] o = new FloatBuffer[r.size()];
            for (int i = 0; i < o.length; i++) { FloatBuffer f = ((OnnxTensor) r.get(i)).getFloatBuffer(); o[i] = fb(f.remaining()); o[i].put(f); o[i].rewind(); }
            return o;
        } finally { for (OnnxTensor x : g.values()) x.close(); synchronized (kilit) { kosu.close(); kosu = null; } }
    }
    private OrtSession ac(String ad) throws Exception {
        kontrol(); int c = Motor.cekirdek(); if (seviye > 1) c = Math.max(1, c / 2);
        try (OrtSession.SessionOptions o = new OrtSession.SessionOptions()) {
            o.setIntraOpNumThreads(c); o.setInterOpNumThreads(1); o.setExecutionMode(OrtSession.SessionOptions.ExecutionMode.SEQUENTIAL);
            // renk çizgesi şerit şerit kurulmuştur; birleştirme yapılırsa bellek katlanır
            o.setOptimizationLevel(ad.equals("renk") ? OrtSession.SessionOptions.OptLevel.NO_OPT : seviye > 2 ? OrtSession.SessionOptions.OptLevel.BASIC_OPT : OrtSession.SessionOptions.OptLevel.ALL_OPT);
            o.setCPUArenaAllocator(false); o.setMemoryPatternOptimization(false);
            if (seviye > 0) o.addConfigEntry("mlas.disable_kleidiai", "1");
            return env.createSession(new File(k, ad + ".onnx").getAbsolutePath(), o);
        }
    }

    // ---- dosyalar ----
    private void indir() throws Exception {
        if (!k.exists() && !k.mkdirs()) throw new Kul("Motor klasörü açılamadı.");
        long top = 0, ol = 0; for (long m : MB) top += m;
        for (int i = 0; i < VERI.length; i++) { if (!tam(k, i)) { new File(k, VERI[i] + ".tam").delete(); al(VERI[i], ol, top); } ol += MB[i]; }
        renk();
    }
    private void hazirla(boolean agir) throws Exception {
        for (int i = 0; i < VERI.length; i++) if (!tam(k, i)) { indir(); break; }
        if (agir) al("adim_4_b.onnx.data", 0, 35);
        renk();
        String v = String.valueOf(BuildConfig.VERSION_CODE);
        if (!v.equals(metin(new File(k, "cizge.v")))) {   // çizgeler APK'dan çıkarılır; eskileri silinir
            for (String c : CIZGE) kopya(c + ".onnx");
            for (String c : new String[]{ "goz_4", "kosul_8", "adim_4", "agac_8", "nokta_8", "adim_4_b", "agac_8_b", "nokta_8_b" }) { new File(k, c + ".onnx").delete(); new File(k, c + ".onnx.tam").delete(); }
            koy(new File(k, "cizge.v"), v.getBytes(StandardCharsets.UTF_8));
        }
    }
    private void kopya(String ad) throws Exception { File f = new File(k, ad); try (InputStream g = getAssets().open("motor2/" + ad); OutputStream o = new FileOutputStream(f)) { byte[] b = new byte[1 << 16]; for (int r; (r = g.read(b)) > 0; ) o.write(b, 0, r); } }
    /* renk ağının ağırlıkları indirilen tek dosyanın içindedir; bellekten okunabilsin diye ayrı dosyaya dizilir */
    private void renk() throws Exception {
        File d = new File(k, "renk_d.onnx.data"), t = new File(k, "renk_d.onnx.data.tam"), s = new File(k, VERI[1]); if (t.exists()) return;
        kopya("renk_d.json"); JSONArray T = new JSONArray(metin(new File(k, "renk_d.json"))); byte[] b = new byte[1 << 16];
        try (RandomAccessFile g = new RandomAccessFile(s, "r"); RandomAccessFile o = new RandomAccessFile(d, "rw")) {
            o.setLength(0);
            for (int i = 0; i < T.length(); i++) { JSONArray q = T.getJSONArray(i); g.seek(q.getLong(0)); o.seek(q.getLong(2)); for (long n = q.getLong(1); n > 0; ) { int r = (int) Math.min(n, b.length); g.readFully(b, 0, r); o.write(b, 0, r); n -= r; } }
        }
        if (!t.createNewFile()) throw new Kul("Motor dosyası kaydedilemedi."); s.delete();
    }
    private void al(String ad, long ol, long top) throws Exception {
        if (new File(k, ad + ".tam").exists()) return;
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

    // ---- bildirimler ----
    private void kontrol() throws Kul { if (dur) throw new Kul("iptal"); }
    private static double sn(long t) { return (System.currentTimeMillis() - t) / 1000.0; }
    private static String sure(long ms) { long s = ms / 1000; return s >= 90 ? Math.round(s / 60.0) + " dk" : s + " sn"; }
    private void ilerle(String m, double v) { try { bildir(new JSONObject().put("t", "is").put("m", m).put("v", v)); } catch (Exception ignored) { } long z = System.currentTimeMillis(); if (z - sonBildirim > 1500) { sonBildirim = z; try { ((NotificationManager) getSystemService(NOTIFICATION_SERVICE)).notify(BILDIRIM, bildirim(m, v)); } catch (Exception ignored) { } } }
    private void hata(String m, String ayr) { try { bildir(new JSONObject().put("t", "hata").put("kul", m).put("ayr", ayr)); } catch (Exception ignored) { } }
    private void bildir(JSONObject o) { if (!"is".equals(o.optString("t"))) sonSoz = true; try { koy(new File(j, "durum.json"), o.put("no", System.nanoTime()).toString().getBytes(StandardCharsets.UTF_8)); } catch (Exception e) { Log.w("Motor2", "durum", e); } }
    private PendingIntent ac() { return PendingIntent.getActivity(this, 0, new Intent(this, Ana.class).addFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP), PendingIntent.FLAG_IMMUTABLE | PendingIntent.FLAG_UPDATE_CURRENT); }
    @SuppressWarnings("deprecation") private Notification.Builder kur() { Notification.Builder b = Build.VERSION.SDK_INT >= 26 ? new Notification.Builder(this, "motor") : new Notification.Builder(this); return b.setSmallIcon(android.R.drawable.ic_menu_gallery).setContentIntent(ac()); }
    private Notification bildirim(String m, double v) { return kur().setContentTitle("Model üretiliyor").setContentText(m).setProgress(100, (int) (v * 100), v <= 0).setOngoing(true).setOnlyAlertOnce(true).build(); }
    private void bittiBildir() { try { ((NotificationManager) getSystemService(NOTIFICATION_SERVICE)).notify(BITTI, kur().setContentTitle("Hesap bitti").setContentText("Modeli görmek için dokun").setAutoCancel(true).build()); } catch (Exception ignored) { } }
    private static String kisa(String m) { m = m == null ? "" : m.replaceAll("\\s+", " "); return m.substring(0, Math.min(140, m.length())); }
}
