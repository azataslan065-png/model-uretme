package com.azat.modeluretme;

import java.util.ArrayList;
import java.util.List;
import org.godotengine.godot.GodotActivity;

/* Godot 4.8 sahnesi. Ayrı süreçte çalışır: motor kapanınca belleği tümüyle geri verilir, üretim ekranı etkilenmez. */
public class OynaSahne extends GodotActivity {
    @Override public List<String> getCommandLine() {
        List<String> l = new ArrayList<>(super.getCommandLine());
        l.add("--main-pack");
        l.add("res://oyna.pck");
        return l;
    }
}
