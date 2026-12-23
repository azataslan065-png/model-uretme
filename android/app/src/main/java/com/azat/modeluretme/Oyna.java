package com.azat.modeluretme;

import android.app.Activity;
import android.content.Intent;
import android.util.Base64;
import android.webkit.JavascriptInterface;
import java.io.File;
import java.io.FileOutputStream;
import java.nio.charset.StandardCharsets;

/* Sayfadaki "Oyna": modeli parça parça alır, Godot sahnesinin okuyacağı yere yazar ve sahneyi açar. */
public class Oyna {
    private final Activity a;
    private FileOutputStream f;
    Oyna(Activity a) { this.a = a; }
    private File klasor() { File k = new File(a.getFilesDir(), "oyna"); k.mkdirs(); return k; }

    @JavascriptInterface public synchronized boolean basla() {
        try { if (f != null) f.close(); f = new FileOutputStream(new File(klasor(), "model.glb")); return true; } catch (Exception e) { f = null; return false; }
    }
    @JavascriptInterface public synchronized boolean yaz(String b64) {
        try { if (f == null) return false; f.write(Base64.decode(b64, Base64.DEFAULT)); return true; } catch (Exception e) { return false; }
    }
    @JavascriptInterface public synchronized boolean ac(String bilgi) {
        try {
            if (f == null) return false;
            f.close(); f = null;
            try (FileOutputStream o = new FileOutputStream(new File(klasor(), "bilgi.json"))) { o.write(bilgi.getBytes(StandardCharsets.UTF_8)); }
            a.runOnUiThread(() -> a.startActivity(new Intent(a, OynaSahne.class)));
            return true;
        } catch (Exception e) { return false; }
    }
}
