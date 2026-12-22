package com.azat.modeluretme;

import android.app.Activity;
import android.content.ContentValues;
import android.net.Uri;
import android.os.Build;
import android.os.Environment;
import android.provider.MediaStore;
import android.util.Base64;
import android.webkit.JavascriptInterface;
import java.io.File;
import java.io.FileOutputStream;
import java.io.OutputStream;
import java.util.HashMap;
import java.util.Map;

/* Model dosyalarını İndirilenler/Model Üretme klasörüne parça parça yazar (büyük dosyalar belleğe sığsın diye). */
final class Dosya {
    private final Activity a;
    private final Map<Integer, Object[]> acik = new HashMap<>();   // no → { akış, uri }
    private int no;
    Dosya(Activity a) { this.a = a; }

    @JavascriptInterface
    public synchronized int basla(String ad, String tur) {
        try {
            String temiz = ad.replaceAll("[\\\\/:*?\"<>|\\x00-\\x1f]", "_");
            OutputStream o; Uri u = null;
            if (Build.VERSION.SDK_INT >= 29) {
                ContentValues v = new ContentValues();
                v.put(MediaStore.Downloads.DISPLAY_NAME, temiz);
                v.put(MediaStore.Downloads.MIME_TYPE, "application/octet-stream");   // uzantı değişmesin
                v.put(MediaStore.Downloads.RELATIVE_PATH, Environment.DIRECTORY_DOWNLOADS + "/Model Üretme");
                v.put(MediaStore.Downloads.IS_PENDING, 1);
                u = a.getContentResolver().insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI, v);
                if (u == null) return 0;
                o = a.getContentResolver().openOutputStream(u);
            } else {
                File d = new File(a.getExternalFilesDir(null), "Model Üretme");
                if (!d.exists() && !d.mkdirs()) return 0;
                o = new FileOutputStream(new File(d, temiz));
            }
            if (o == null) return 0;
            acik.put(++no, new Object[]{ o, u });
            return no;
        } catch (Exception e) { return 0; }
    }

    @JavascriptInterface
    public synchronized boolean ekle(int k, String b64) {
        Object[] x = acik.get(k);
        if (x == null) return false;
        try { ((OutputStream) x[0]).write(Base64.decode(b64, Base64.DEFAULT)); return true; }
        catch (Exception e) {
            acik.remove(k);
            try { ((OutputStream) x[0]).close(); } catch (Exception ignored) { }
            if (x[1] != null) try { a.getContentResolver().delete((Uri) x[1], null, null); } catch (Exception ignored) { }
            return false;
        }
    }

    @JavascriptInterface
    public synchronized void bitir(int k) {
        Object[] x = acik.remove(k);
        if (x == null) return;
        try { ((OutputStream) x[0]).close(); } catch (Exception ignored) { }
        if (x[1] != null) { ContentValues v = new ContentValues(); v.put(MediaStore.Downloads.IS_PENDING, 0); a.getContentResolver().update((Uri) x[1], v, null, null); }
    }
}
