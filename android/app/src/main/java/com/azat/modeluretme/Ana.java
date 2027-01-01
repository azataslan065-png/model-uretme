package com.azat.modeluretme;

import android.app.Activity;
import android.content.ActivityNotFoundException;
import android.content.ContentValues;
import android.content.Intent;
import android.graphics.Color;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.provider.MediaStore;

import android.view.View;
import android.view.WindowManager;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import java.io.InputStream;
import java.util.HashMap;
import java.util.Locale;
import java.util.Map;

/* Model Üretme kabuğu. Sayfa ve veri APK'ya gömülüdür (bkz. ver()); fotoğraf motoru telefonda çalışır (bkz. Motor). */
public class Ana extends Activity {
    private static final String EV = "azataslan065-png.github.io", YOL = BuildConfig.YOL;
    private static final String ZEMIN = "#17191b";
    private static final int DOSYA = 41;
    private WebView w;
    private Motor motor;
    private Motor2 motor2;
    private ValueCallback<Uri[]> dosyaGeri;
    private Uri cekilen;
    private static long sonKurma;


    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        if (Build.VERSION.SDK_INT >= 28) getWindow().getAttributes().layoutInDisplayCutoutMode = WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES;
        
        w = new WebView(this);
        w.setBackgroundColor(Color.parseColor(ZEMIN));
        setContentView(w);
        WebSettings s = w.getSettings();
        Yakinlastirma.kur(w);   // iki parmakla yakınlaştırma kapalı
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setDatabaseEnabled(true);
        s.setAllowFileAccess(false);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setTextZoom(100);
        s.setUserAgentString(s.getUserAgentString() + " ModelUretmeApp/" + BuildConfig.VERSION_CODE);
        w.setOverScrollMode(View.OVER_SCROLL_NEVER);
        w.addJavascriptInterface(new Oyna(this), "ModelOyna");   // Godot sahnesi
        w.addJavascriptInterface(new Dosya(this), "ModelDosya");   // model dosyalarını kaydetme
        w.addJavascriptInterface(motor = new Motor(this, w), "ModelMotor");   // fotoğraftan 3B hesabı
        w.addJavascriptInterface(motor2 = new Motor2(this, w, motor), "ModelMotor2");   // yüksek kalite fotoğraf motoru
        w.addJavascriptInterface(new Ekran(), "ModelEkran");   // tam ekran düğmesi: telefonun üst ve alt çubukları
        if (BuildConfig.SINA) WebView.setWebContentsDebuggingEnabled(true);   // yalnız GitHub'daki deneme derlemesi

        w.setWebViewClient(new WebViewClient() {
            @Override public void onPageCommitVisible(WebView v, String u) { super.onPageCommitVisible(v, u); Yakinlastirma.engelle(v); }
            @Override public void onPageFinished(WebView v, String u) { super.onPageFinished(v, u); Yakinlastirma.engelle(v); }
            @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
                if (!r.isForMainFrame()) return false;
                Uri u = r.getUrl(); String p = u.getPath();
                if (EV.equals(u.getHost()) && p != null && p.startsWith(YOL)) return false;
                try { startActivity(new Intent(Intent.ACTION_VIEW, u)); } catch (Exception ignored) { }
                return true;
            }
            /* bellek daralınca telefon sayfanın sürecini kapatabilir; ele alınmazsa uygulama da kapanır. Ekran yeniden kurulur, süren hesaba bağlanılır. */
            @Override public boolean onRenderProcessGone(WebView v, android.webkit.RenderProcessGoneDetail d) {
                android.util.Log.w("Model", "sayfa süreci kapandı, çökme=" + (Build.VERSION.SDK_INT >= 26 && d.didCrash()));
                if (v != w) return true;
                long z = System.currentTimeMillis(); if (motor2 != null) motor2.kapat(); WebView e = w; w = null; ((android.view.ViewGroup) e.getParent()).removeView(e); e.destroy();
                if (z - sonKurma < 8000) finish(); else { sonKurma = z; recreate(); } return true;
            }
            @Override public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) { return ver(r); }
        });
        w.setWebChromeClient(new WebChromeClient() {
            @Override public boolean onShowFileChooser(WebView v, ValueCallback<Uri[]> g, FileChooserParams p) {
                if (dosyaGeri != null) dosyaGeri.onReceiveValue(null);
                dosyaGeri = g; cekilen = null;
                boolean resim = false;
                for (String t : p.getAcceptTypes()) if (t != null && t.startsWith("image")) resim = true;
                Intent sec = new Intent(Intent.ACTION_GET_CONTENT).addCategory(Intent.CATEGORY_OPENABLE).setType(resim ? "image/*" : "*/*");
                Intent secici = Intent.createChooser(sec, resim ? "Fotoğraf" : "Dosya seç");
                if (resim) {   // fotoğraf çek seçeneği: kamera uygulaması tam boy fotoğrafı Galeri'ye kaydeder, sayfa küçültür
                    try {
                        ContentValues cv = new ContentValues();
                        cv.put(MediaStore.Images.Media.DISPLAY_NAME, "model-uretme-" + System.currentTimeMillis() + ".jpg");
                        cv.put(MediaStore.Images.Media.MIME_TYPE, "image/jpeg");
                        if (Build.VERSION.SDK_INT >= 29) cv.put(MediaStore.Images.Media.RELATIVE_PATH, "Pictures/Model Üretme");
                        cekilen = getContentResolver().insert(MediaStore.Images.Media.EXTERNAL_CONTENT_URI, cv);
                        if (cekilen != null) secici.putExtra(Intent.EXTRA_INITIAL_INTENTS, new Intent[]{ new Intent(MediaStore.ACTION_IMAGE_CAPTURE).putExtra(MediaStore.EXTRA_OUTPUT, cekilen) });
                    } catch (Exception ignored) { cekilen = null; }
                }
                try { startActivityForResult(secici, DOSYA); }
                catch (ActivityNotFoundException e) { dosyaGeri = null; return false; }
                return true;
            }
        });
        w.loadUrl("https://" + EV + YOL + BuildConfig.SAYFA);
        Magaza.denetle(this);   // güncelleme yalnızca Uygulama Merkezi'nden (bkz. Magaza)
    }

    @Override protected void onActivityResult(int kod, int sonuc, Intent veri) {
        super.onActivityResult(kod, sonuc, veri);
        if (kod != DOSYA || dosyaGeri == null) return;
        Uri[] r = null;
        if (sonuc == RESULT_OK) {
            // bazı galeriler seçileni getData yerine ClipData ile yollar
            if (veri != null && veri.getData() != null) r = new Uri[]{ veri.getData() };
            else if (veri != null && veri.getClipData() != null && veri.getClipData().getItemCount() > 0 && veri.getClipData().getItemAt(0).getUri() != null) r = new Uri[]{ veri.getClipData().getItemAt(0).getUri() };
            else if (cekilen != null && dolu(cekilen)) r = new Uri[]{ cekilen };   // kameradan
        }
        // kamera kullanılmadıysa ayrılan boş kayıt Galeri'de kalmasın
        if (cekilen != null && (r == null || !cekilen.equals(r[0]))) { try { getContentResolver().delete(cekilen, null, null); } catch (Exception ignored) { } }
        dosyaGeri.onReceiveValue(r);
        dosyaGeri = null; cekilen = null;
    }

    private class Ekran {
        /** landscape / portrait: ekranı çevirir; boş: serbest bırakır. Telefonun otomatik döndürmesi kapalıyken de çalışır. */
        @android.webkit.JavascriptInterface public void yon(final String y) {
            runOnUiThread(() -> setRequestedOrientation("landscape".equals(y) ? android.content.pm.ActivityInfo.SCREEN_ORIENTATION_SENSOR_LANDSCAPE
                : "portrait".equals(y) ? android.content.pm.ActivityInfo.SCREEN_ORIENTATION_SENSOR_PORTRAIT : android.content.pm.ActivityInfo.SCREEN_ORIENTATION_UNSPECIFIED));
        }
        @android.webkit.JavascriptInterface public void tam(final boolean ac) {
            runOnUiThread(() -> {
                View d = getWindow().getDecorView();
                if (Build.VERSION.SDK_INT >= 30) {
                    android.view.WindowInsetsController c = d.getWindowInsetsController(); if (c == null) return;
                    int t = android.view.WindowInsets.Type.systemBars();
                    if (ac) { c.setSystemBarsBehavior(android.view.WindowInsetsController.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE); c.hide(t); } else c.show(t);
                } else {
                    int f = View.SYSTEM_UI_FLAG_FULLSCREEN | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY;
                    d.setSystemUiVisibility(ac ? d.getSystemUiVisibility() | f : d.getSystemUiVisibility() & ~f);
                }
            });
        }
    }

    private boolean dolu(Uri u) {
        try (InputStream i = getContentResolver().openInputStream(u)) { return i != null && i.read() >= 0; } catch (Exception e) { return false; }
    }

    /* Sayfa ve simgeler APK içinden verilir. */
    private WebResourceResponse ver(WebResourceRequest r) {
        try {
            Uri u = r.getUrl();
            if (!"GET".equalsIgnoreCase(r.getMethod()) || !EV.equals(u.getHost())) return null;
            String p = u.getPath();
            if (p == null || !p.startsWith(YOL)) return null;
            String ad = p.substring(YOL.length());
            if (ad.isEmpty()) ad = BuildConfig.SAYFA;
            if (ad.contains("..") || ad.startsWith("/")) return null;
            if (ad.equals("sw.js")) return new WebResourceResponse("text/javascript", "utf-8", 404, "Yok", new HashMap<String, String>(), new java.io.ByteArrayInputStream(new byte[0]));
            if (ad.equals("motor-sonuc") || ad.equals("motor-ag") || ad.equals("motor2-sonuc")) {   // yerel motorun sonucu ve ağ dosyası
                InputStream m = null;
                if (ad.equals("motor-ag")) m = new java.io.FileInputStream(motor.ag());
                else if (ad.equals("motor2-sonuc")) { java.io.File f = motor2.sonuc(); if (f != null) m = new java.io.FileInputStream(f); }
                else { byte[] s = motor.sonucAl(); if (s != null) m = new java.io.ByteArrayInputStream(s); }
                if (m == null) return new WebResourceResponse("text/plain", "utf-8", 404, "Yok", new HashMap<String, String>(), new java.io.ByteArrayInputStream(new byte[0]));
                Map<String, String> h = new HashMap<>(); h.put("Cache-Control", "no-store");
                return new WebResourceResponse("application/octet-stream", null, 200, "OK", h, m);
            }
            String tur = ad.endsWith(".html") ? "text/html" : (ad.endsWith(".js") || ad.endsWith(".mjs")) ? "text/javascript" : ad.endsWith(".wasm") ? "application/wasm" : ad.endsWith(".onnx") ? "application/octet-stream" : ad.endsWith(".png") ? "image/png"
                       : ad.endsWith(".svg") ? "image/svg+xml" : ad.endsWith(".bin") ? "application/octet-stream" : ad.endsWith(".webmanifest") ? "application/manifest+json" : null;
            if (tur == null) return null;
            InputStream in = getAssets().open(ad);
            Map<String, String> hd = new HashMap<>(); hd.put("Cache-Control", "no-store");
            return new WebResourceResponse(tur, (tur.startsWith("image/png") || tur.startsWith("application/octet") || tur.equals("application/wasm")) ? null : "utf-8", 200, "OK", hd, in);
        } catch (Exception e) { return null; }
    }

    @Override public void onBackPressed() { if (w != null && w.canGoBack()) w.goBack(); else finish(); }
    /* izin penceresi öndeyken sayfa durmasın: yalnız ekrandan tamamen çıkınca duraklar */
    @Override protected void onStop() { super.onStop(); if (w != null) w.onPause(); }
    @Override protected void onStart() { super.onStart(); if (w != null) w.onResume(); }
    @Override protected void onResume() { super.onResume(); Magaza.denetle(this); }
    @Override public void onTrimMemory(int s) { super.onTrimMemory(s); if (motor != null && s >= TRIM_MEMORY_BACKGROUND) motor.hafifle(); }
    @Override protected void onDestroy() { if (motor != null) motor.kapat(); if (motor2 != null) motor2.kapat(); if (w != null) w.destroy(); super.onDestroy(); }
}
