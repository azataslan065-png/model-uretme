package com.azat.modeluretme;

import android.app.Activity;
import android.app.ActivityManager;
import android.app.NotificationManager;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.content.ServiceConnection;
import android.os.Build;
import android.os.Handler;
import android.os.IBinder;
import android.os.Looper;
import android.util.Base64;
import android.util.Log;
import android.view.WindowManager;
import android.webkit.JavascriptInterface;
import android.webkit.WebView;
import java.io.File;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import org.json.JSONObject;

/* Yüksek kalite motorun sayfayla konuşan tarafı. Hesap ayrı süreçtedir (MotorIs). İstek ve kayıtlar diskte durur; süreç kapanırsa iş son aşamadan yeniden başlatılır. */
final class Motor2 {
    private static final int B = 1024;
    private final Activity a;
    private final WebView w;
    private final Motor hizli;
    private final File k, j;
    private final Handler h = new Handler(Looper.getMainLooper());
    private volatile boolean izle, iptal;
    private String ne = "";
    private long sonNo, basla;
    private boolean bagli;
    private final ServiceConnection bag = new ServiceConnection() { @Override public void onServiceConnected(ComponentName n, IBinder b) { } @Override public void onServiceDisconnected(ComponentName n) { } };

    Motor2(Activity a, WebView w, Motor hizli) { this.a = a; this.w = w; this.hizli = hizli; k = MotorIs.kok(a); j = MotorIs.isk(a); }

    private boolean canli() { return System.currentTimeMillis() - new File(j, "kalp").lastModified() < 12000; }
    @JavascriptInterface public String durum() {
        try {
            JSONObject o = new JSONObject(); boolean hz = true; long eksik = 0;
            for (int i = 0; i < MotorIs.VERI.length; i++) if (!MotorIs.tam(k, i)) { hz = false; eksik += MotorIs.MB[i]; }
            ActivityManager.MemoryInfo m = new ActivityManager.MemoryInfo(); ((ActivityManager) a.getSystemService(Context.ACTIVITY_SERVICE)).getMemoryInfo(m);
            o.put("hazir", hz).put("eksik", eksik).put("mesgul", izle).put("cek", Motor.cekirdek()).put("ram", m.totalMem >> 20).put("bosRam", m.availMem >> 20);
            String q = MotorIs.metin(new File(j, "istek.json"));
            if (q != null) { JSONObject r = new JSONObject(q), y = new JSONObject().put("agir", r.optInt("n") == 8192).put("adim", r.optInt("adim")).put("bitti", new File(j, "bitti.json").exists()).put("surer", canli()).put("olum", r.optInt("olum")).put("neden", r.optString("neden")); String s = MotorIs.metin(new File(j, "asama.json")); if (s != null) y.put("yer", new JSONObject(s).optString("yer")).put("v", new JSONObject(s).optDouble("v")); o.put("yarim", y); }
            for (int n : new int[]{ 4096, 8192 }) { String s = MotorIs.metin(new File(k, "adim_" + n + ".sn")); if (s != null) o.put("sn" + n, Long.parseLong(s.trim()) / 1000); }
            return o.toString();
        } catch (Exception e) { return "{}"; }
    }
    /* uygulamanın kendisi beklenmedik biçimde kapandıysa telefonun bildirdiği neden */
    @JavascriptInterface public String kapanma() {
        try {
            File f = new File(k, "bakildi"); long son = f.lastModified(); String[] n = MotorIs.neden(a, "", son + 1); k.mkdirs(); if (!f.exists()) f.createNewFile(); f.setLastModified(System.currentTimeMillis());
            return n[0].matches("bellek|cokme|diger") ? n[1] : "";
        } catch (Exception e) { return ""; }
    }
    @JavascriptInterface public void indir() { baslat("indir"); }
    /* b64: 1024×1024×3 bayt (RGB, siyah zemin). Aynı fotoğrafın yarım kalmış işi varsa ondan sürer. */
    @JavascriptInterface public void hesapla(String b64, int adim, int tohum) { istek(b64, adim, tohum, 4096); }
    @JavascriptInterface public void hesaplaAgir(String b64, int adim, int tohum) { istek(b64, adim, tohum, 8192); }
    private void istek(String b64, int adim, int tohum, int n) {
        try {
            if (canli() && !izle) { hata("Motor zaten çalışıyor. Bitmesini bekle.", ""); return; }
            byte[] g = Base64.decode(b64, Base64.DEFAULT); if (g.length != 3 * B * B) { hata("Fotoğraf hazırlanamadı.", ""); return; }
            adim = Math.max(4, Math.min(20, adim)); String iz = Base64.encodeToString(MessageDigest.getInstance("SHA-256").digest(g), Base64.NO_WRAP) + "/" + adim + "/" + n;
            String q = MotorIs.metin(new File(j, "istek.json"));
            if (q == null || !iz.equals(new JSONObject(q).optString("iz"))) {
                temizle(); j.mkdirs(); MotorIs.koy(new File(j, "foto.rgb"), g);
                MotorIs.koy(new File(j, "istek.json"), new JSONObject().put("iz", iz).put("n", n).put("adim", adim).put("tohum", tohum).toString().getBytes(StandardCharsets.UTF_8));
            }
            devam();
        } catch (Exception e) { Log.e("Motor2", "istek", e); hata("Telefonda yeterli boş alan yok. Yer açıp yeniden dene.", kisa(e)); }
    }
    /* diskteki işi sürdürür: bitmişse sonucu bildirir, çalışıyorsa izler, durmuşsa yeniden başlatır */
    @JavascriptInterface public void devam() {
        String b = MotorIs.metin(new File(j, "bitti.json"));
        if (b != null && new File(j, "sonuc.splat").exists()) { h.post(() -> { try { bildir(new JSONObject(b)); } catch (Exception ignored) { } }); return; }
        if (!new File(j, "istek.json").exists()) { hata("Sürdürülecek iş bulunamadı.", ""); return; }
        baslat("uret");
    }
    @JavascriptInterface public void iptal() { iptal = true; try { a.startService(new Intent(a, MotorIs.class).putExtra("ne", "iptal")); } catch (Exception e) { Log.w("Motor2", "iptal", e); } if (!izle) temizle(); }
    /* model kuruldu ya da iş bırakıldı: kayıtlar silinir */
    @JavascriptInterface public void temizle() { if (canli() && izle && !iptal) return; File[] l = j.listFiles(); if (l != null) for (File f : l) f.delete(); }
    @JavascriptInterface public void sil() { if (canli()) return; temizle(); File[] l = k.listFiles(); if (l != null) for (File f : l) if (f.isFile() && !f.getName().equals("bakildi")) f.delete(); }
    File sonuc() { File f = new File(j, "sonuc.splat"); return f.exists() ? f : null; }
    /* sayfa kapansa da hesap sürer; yalnız izleme biter */
    void kapat() { izle = false; h.removeCallbacksAndMessages(null); birak(); }

    private void baslat(String is) {
        h.post(() -> {
            if (izle) { hata("Motor zaten çalışıyor. Bitmesini bekle.", ""); return; }
            izle = true; iptal = false; ne = is; ekran(true); hizli.hafifle(); sonNo = 0;
            if (!canli()) new File(j, "durum.json").delete();
            if (Build.VERSION.SDK_INT >= 33 && a.checkSelfPermission("android.permission.POST_NOTIFICATIONS") != 0) a.requestPermissions(new String[]{ "android.permission.POST_NOTIFICATIONS" }, 43);
            calistir(); h.postDelayed(this::bak, 300);
        });
    }
    private void calistir() {
        basla = System.currentTimeMillis(); Intent i = new Intent(a, MotorIs.class).putExtra("ne", ne);
        try { if (Build.VERSION.SDK_INT >= 26) a.startForegroundService(i); else a.startService(i); } catch (Exception e) { Log.w("Motor2", "başlat", e); }
        try { if (!bagli) bagli = a.bindService(i, bag, Context.BIND_AUTO_CREATE | Context.BIND_IMPORTANT); } catch (Exception e) { Log.w("Motor2", "bağ", e); }
    }
    private void birak() { if (bagli) try { bagli = false; a.unbindService(bag); } catch (Exception ignored) { } }
    private void bak() {
        if (!izle) return;
        try {
            String s = MotorIs.metin(new File(j, "durum.json"));
            if (s != null && s.length() > 0) {
                JSONObject o = new JSONObject(s);
                if (o.optLong("no") != sonNo) {
                    sonNo = o.optLong("no"); String t = o.optString("t"); if (!t.equals("is")) { bitir(); if (iptal) temizle(); }
                    if (t.equals("bitti")) ((NotificationManager) a.getSystemService(Context.NOTIFICATION_SERVICE)).cancel(MotorIs.BITTI);
                    bildir(o); if (!t.equals("is")) return;
                }
            }
            if (!canli() && System.currentTimeMillis() - basla > 15000) {   // süreç kapanmış: son aşamadan yeniden başlat
                if (iptal) { bitir(); temizle(); hata("", "iptal"); return; }
                String[] n = MotorIs.neden(a, ":motor", basla - 1000); double v = .02; String q = MotorIs.metin(new File(j, "asama.json")); if (q != null) v = new JSONObject(q).optDouble("v", v);
                Log.w("Motor2", "motor süreci kapandı: " + n[1]); bildir(new JSONObject().put("t", "is").put("m", n[0].equals("bellek") ? "Telefonun belleği doldu, kaldığı yerden sürüyor" : "Motor kapandı, kaldığı yerden sürüyor").put("v", v).put("yeniden", n[1]));
                calistir();
            }
        } catch (Exception e) { Log.w("Motor2", "izle", e); }
        h.postDelayed(this::bak, 400);
    }
    private void bitir() { izle = false; ekran(false); birak(); }
    private void ekran(boolean acik) { if (acik) a.getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON); else a.getWindow().clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON); }
    private void hata(String m, String ayr) { try { bildir(new JSONObject().put("t", "hata").put("kul", m).put("ayr", ayr)); } catch (Exception ignored) { } }
    private void bildir(JSONObject o) { a.runOnUiThread(() -> { try { w.evaluateJavascript("window.__motor2&&window.__motor2(" + o + ")", null); } catch (Exception ignored) { } }); }
    private static String kisa(Exception e) { String m = String.valueOf(e.getMessage()); return m.substring(0, Math.min(140, m.length())); }
}
