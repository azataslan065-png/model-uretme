extends Node3D
# Üretilen modeli türüne göre oynatır: canlı yürür ve koşar, araç sürülür, uçan uçar, eşya fizikle devrilir.
const CANLI := ["insan", "dort", "dino", "kus", "yilan", "orumcek", "bocek"]
const ARAC := ["araba", "ikiteker", "tren", "tank"]
const UCAN := ["ucak", "heli"]
var bilgi := {}
var tur := "esya"
var govde: Node3D            # hareket eden düğüm
var kap: Node3D              # modelin bağlı olduğu düğüm
var ap: AnimationPlayer
var kam: Camera3D
var boy := 1.0               # dünyadaki uzunluk (m)
var yuk := 1.0
var hiz := 0.0
var dusey := 0.0
var yon := 0.0
var egim := 0.0
var yatis := 0.0
var kol := Vector2.ZERO      # sanal kol, -1..1
var kosu := false
var zipla := false
var havada := false          # kuş / uçan
var eylem := ""
var eylem_son := 0.0
var kam_yaw := 0.6
var kam_pit := 0.32
var kam_uz := 1.0
var dokun := {}
var kol_id := -1
var kol_bas := Vector2.ZERO
var ui: Control
var yazi: Label
var kareler := 0

func _ready() -> void:
	get_viewport().msaa_3d = Viewport.MSAA_2X
	_dunya()
	_model()
	_arayuz()
	print("OYNA hazir tur=", tur, " klip=", ap.get_animation_list() if ap else [], " boy=", boy)

func _mat(r: Color, p := 0.9) -> StandardMaterial3D:
	var m := StandardMaterial3D.new()
	m.albedo_color = r
	m.roughness = p
	return m

func _dunya() -> void:
	var e := Environment.new()
	var g := Sky.new()
	var s := ProceduralSkyMaterial.new()
	s.sky_top_color = Color(0.30, 0.50, 0.78)
	s.sky_horizon_color = Color(0.74, 0.82, 0.88)
	s.ground_bottom_color = Color(0.30, 0.34, 0.30)
	s.ground_horizon_color = Color(0.70, 0.76, 0.76)
	g.sky_material = s
	e.background_mode = Environment.BG_SKY
	e.sky = g
	e.ambient_light_source = Environment.AMBIENT_SOURCE_SKY
	e.ambient_light_energy = 0.16
	e.tonemap_mode = Environment.TONE_MAPPER_LINEAR
	e.fog_enabled = true
	e.fog_light_color = Color(0.74, 0.82, 0.88)
	e.fog_density = 0.0025
	var w := WorldEnvironment.new()
	w.environment = e
	add_child(w)
	var l := DirectionalLight3D.new()
	l.rotation = Vector3(-0.95, 0.7, 0)
	l.light_energy = 0.62
	l.shadow_enabled = true
	l.directional_shadow_max_distance = 45.0
	add_child(l)
	kam = Camera3D.new()
	kam.fov = 55
	kam.far = 600
	add_child(kam)

func _zemin() -> void:
	var su := tur == "gemi" or tur == "balik"
	var b := StaticBody3D.new()
	var c := CollisionShape3D.new()
	c.shape = WorldBoundaryShape3D.new()
	b.add_child(c)
	var m := MeshInstance3D.new()
	var p := PlaneMesh.new()
	p.size = Vector2(500, 500)
	m.mesh = p
	var sh := Shader.new()
	sh.code = "shader_type spatial;\nvarying vec3 w;\nuniform vec3 a:source_color;\nuniform vec3 b:source_color;\nuniform float su;\nvoid vertex(){w=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz;}\nfloat h(vec2 p){return fract(sin(dot(p,vec2(12.9,78.2)))*43758.5);}\nfloat n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.0-2.0*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}\nvoid fragment(){vec2 q=w.xz;float t=n(q*.25)*.6+n(q*1.7)*.28+n(q*9.0)*.12;if(su>.5){t=n(q*.5+TIME*.25)*.6+n(q*1.9-TIME*.4)*.4;}vec2 g=abs(fract(q/4.0+.5)-.5);float c=1.0-smoothstep(.0,.012,min(g.x,g.y));ALBEDO=mix(a,b,t)*(1.0-c*.10*(1.0-su));ROUGHNESS=mix(.95,.15,su);}"
	var sm := ShaderMaterial.new()
	sm.shader = sh
	sm.set_shader_parameter("a", Color(0.05, 0.22, 0.32) if su else Color(0.24, 0.33, 0.16))
	sm.set_shader_parameter("b", Color(0.16, 0.42, 0.50) if su else Color(0.44, 0.50, 0.27))
	sm.set_shader_parameter("su", 1.0 if su else 0.0)
	m.material_override = sm
	b.add_child(m)
	add_child(b)
	if su:
		return
	var rn := RandomNumberGenerator.new()
	rn.seed = 7
	# rampalar
	for i in 5:
		var r := StaticBody3D.new()
		var bm := BoxMesh.new()
		bm.size = Vector3(5, 0.4, 9)
		_kutu(r, bm, Color(0.60, 0.56, 0.50))
		var a := i * TAU / 5.0 + 0.4
		r.position = Vector3(sin(a) * 26, 0.85, cos(a) * 26)
		r.rotation = Vector3(-0.21, a, 0)
		add_child(r)
	# devrilen kutular
	for k in 4:
		var a2 := k * TAU / 4.0 + 1.0
		for j in 6:
			var r2 := RigidBody3D.new()
			var b2 := BoxMesh.new()
			b2.size = Vector3.ONE * 0.8
			_kutu(r2, b2, Color.from_hsv(0.06 + 0.04 * j, 0.55, 0.72))
			r2.mass = 6.0
			r2.position = Vector3(sin(a2) * 14 + (j % 3) * 0.85, 0.42 + (0.82 if j > 2 else 0.0), cos(a2) * 14)
			add_child(r2)
	# ağaçlar
	for t in 46:
		var a3 := rn.randf() * TAU
		var d := rn.randf_range(34, 120)
		var ag := StaticBody3D.new()
		var gv := MeshInstance3D.new()
		var cy := CylinderMesh.new()
		cy.top_radius = 0.14
		cy.bottom_radius = 0.24
		cy.height = 2.2
		gv.mesh = cy
		gv.position.y = 1.1
		gv.material_override = _mat(Color(0.33, 0.24, 0.16))
		ag.add_child(gv)
		for q in 3:
			var y := MeshInstance3D.new()
			var kn := CylinderMesh.new()
			kn.top_radius = 0.0
			kn.bottom_radius = 1.7 - q * 0.42
			kn.height = 2.0
			kn.radial_segments = 9
			y.mesh = kn
			y.position.y = 2.6 + q * 1.15
			y.material_override = _mat(Color(0.16, 0.34, 0.17).lerp(Color(0.27, 0.42, 0.18), rn.randf()))
			ag.add_child(y)
		var cs := CollisionShape3D.new()
		var cp := CylinderShape3D.new()
		cp.radius = 0.3
		cp.height = 4
		cs.shape = cp
		cs.position.y = 2
		ag.add_child(cs)
		ag.position = Vector3(sin(a3) * d, 0, cos(a3) * d)
		ag.scale = Vector3.ONE * rn.randf_range(0.8, 1.7)
		add_child(ag)

func _kutu(b: Node3D, m: BoxMesh, r: Color) -> void:
	var mi := MeshInstance3D.new()
	mi.mesh = m
	mi.material_override = _mat(r)
	b.add_child(mi)
	var c := CollisionShape3D.new()
	var s := BoxShape3D.new()
	s.size = m.size
	c.shape = s
	b.add_child(c)

func _kutusu(n: Node, m: Transform3D, k: Array) -> void:
	var t := m
	if n is Node3D:
		t = m * (n as Node3D).transform
	if n is MeshInstance3D and (n as MeshInstance3D).mesh:
		var a: AABB = t * (n as MeshInstance3D).get_aabb()
		k[0] = a if k.is_empty() or k[0] == null else (k[0] as AABB).merge(a)
	for c in n.get_children():
		_kutusu(c, t, k)

func _bul(n: Node, tip: String) -> Node:
	if n.is_class(tip):
		return n
	for c in n.get_children():
		var r := _bul(c, tip)
		if r:
			return r
	return null

func _yol() -> String:
	return "/oyna/" if OS.has_feature("web") else "user://oyna/"

func _model() -> void:
	var f := FileAccess.open(_yol() + "bilgi.json", FileAccess.READ)
	if f:
		var j = JSON.parse_string(f.get_as_text())
		if j is Dictionary:
			bilgi = j
	tur = str(bilgi.get("tur", "esya"))
	_zemin()
	var d := GLTFDocument.new()
	var st := GLTFState.new()
	var ic: Node = null
	var h := d.append_from_file(_yol() + "model.glb", st)
	if h == OK:
		ic = d.generate_scene(st)
	if ic == null:
		push_error("OYNA model acilamadi " + str(h))
		ic = Node3D.new()
		var mi := MeshInstance3D.new()
		mi.mesh = BoxMesh.new()
		ic.add_child(mi)
	var k := [null]
	_kutusu(ic, Transform3D.IDENTITY, k)
	var a: AABB = k[0] if k[0] != null else AABB(Vector3(-0.5, 0, -0.5), Vector3.ONE)
	var hedef: float = {"araba": 4.4, "ikiteker": 2.2, "ucak": 9.0, "heli": 7.0, "gemi": 9.0, "tren": 9.0, "tank": 6.0, "insan": 1.8, "kus": 1.6, "esya": 1.6, "yemek": 1.0, "yapi": 9.0, "bitki": 2.5}.get(tur, 3.4)
	var en: float = max(a.size.x, max(a.size.y, a.size.z))
	var o: float = hedef / max(0.0001, en)
	boy = a.size.z * o
	yuk = a.size.y * o
	kap = Node3D.new()
	var tas := Node3D.new()
	tas.scale = Vector3.ONE * o
	tas.position = Vector3(-(a.position.x + a.size.x / 2) * o, -a.position.y * o, -(a.position.z + a.size.z / 2) * o)
	tas.add_child(ic)
	kap.add_child(tas)
	ap = _bul(ic, "AnimationPlayer") as AnimationPlayer
	if ap:
		for n in ap.get_animation_list():
			var an := ap.get_animation(n)
			an.loop_mode = Animation.LOOP_NONE if n in bilgi.get("tek", []) else Animation.LOOP_LINEAR
	var sk := CollisionShape3D.new()
	if tur in CANLI or tur in ARAC or tur in UCAN or tur == "gemi" or tur == "balik":
		var b := CharacterBody3D.new()
		var r: float = clamp(min(a.size.x, a.size.y) * o * 0.42, 0.12, 1.4)
		var cs := CapsuleShape3D.new()
		cs.radius = r
		if tur in CANLI:
			cs.height = max(yuk * 0.95, r * 2.01)
			sk.position.y = cs.height / 2
		else:
			cs.height = max(boy * 0.95, r * 2.01)
			sk.rotation.x = PI / 2
			sk.position.y = r
		sk.shape = cs
		b.floor_max_angle = 0.9
		b.floor_snap_length = 0.35
		govde = b
		b.add_child(sk)
		b.add_child(kap)
		b.position = Vector3(0, 0.05, 0)
	else:
		var rb := RigidBody3D.new()
		var bs := BoxShape3D.new()
		bs.size = a.size * o * Vector3(0.94, 1.0, 0.94)
		sk.shape = bs
		rb.mass = 12
		rb.continuous_cd = true
		rb.add_child(sk)
		kap.position.y = -yuk / 2
		rb.add_child(kap)
		rb.position = Vector3(0, yuk / 2 + (0.0 if tur == "yapi" else 1.2), 0)
		rb.freeze = tur == "yapi"
		govde = rb
	add_child(govde)
	kam_uz = max(boy, yuk) * 1.25 + 2.6
	havada = tur in UCAN and false

func _klip(tip: String) -> String:
	var k = bilgi.get("klip", {})
	var n := str(k.get(tip, ""))
	return n if ap and ap.has_animation(n) else ""

func _oynat(n: String, hz := 1.0) -> void:
	if ap == null or n == "":
		return
	if ap.current_animation != n:
		ap.play(n, 0.22)
	ap.speed_scale = hz

func _arayuz() -> void:
	var cl := CanvasLayer.new()
	add_child(cl)
	ui = Control.new()
	ui.set_anchors_preset(Control.PRESET_FULL_RECT)
	ui.mouse_filter = Control.MOUSE_FILTER_IGNORE
	ui.draw.connect(_ciz)
	cl.add_child(ui)
	yazi = Label.new()
	yazi.add_theme_color_override("font_outline_color", Color(0.08, 0.1, 0.12, 0.92))
	yazi.add_theme_constant_override("outline_size", 9)
	yazi.position = Vector2(28, 96)
	yazi.text = str(bilgi.get("ad", "Model"))
	yazi.add_theme_font_size_override("font_size", 34)
	yazi.add_theme_color_override("font_shadow_color", Color(0, 0, 0, 0.5))
	cl.add_child(yazi)
	_dugme(cl, "Kapat", Vector2(1, 0), Vector2(-190, 84), _kapat)
	var y := -170
	var l := []
	if tur in CANLI:
		l = [["Koş", "kos"], ["Zıpla", "zip"]]
		if tur == "kus" and _klip("uc") != "":
			l = [["Uç / kon", "uc"]]
		elif tur in ["yilan", "orumcek", "bocek"]:
			l = [["Hızlan", "kos"]]
	elif tur in ARAC:
		l = [["Turbo", "kos"], ["Fren", "fren"]]
	elif tur in UCAN:
		l = [["Yüksel", "yuk"], ["Alçal", "alc"]]
	elif tur == "gemi" or tur == "balik":
		l = [["Hızlan", "kos"]]
	else:
		l = [["Fırlat", "firlat"], ["Kaldır", "kaldir"]]
	for q in l:
		_dugme(cl, q[0], Vector2(1, 1), Vector2(-240, y), Callable(), q[1])
		y -= 116
	var ey: Array = bilgi.get("eylem", [])
	for i in min(3, ey.size()):
		var n := str(ey[i])
		if ap and ap.has_animation(n):
			_dugme(cl, str(bilgi.get("gor", {}).get(n, n)), Vector2(1, 1), Vector2(-240, y), func(): _eylem(n))
			y -= 116

var basili := {}
func _dugme(cl: CanvasLayer, ad: String, cap: Vector2, yer: Vector2, f: Callable, tut := "") -> void:
	var b := Button.new()
	b.text = ad
	b.custom_minimum_size = Vector2(200, 96) if cap.y > 0.5 else Vector2(160, 76)
	b.anchor_left = cap.x
	b.anchor_right = cap.x
	b.anchor_top = cap.y
	b.anchor_bottom = cap.y
	b.offset_left = yer.x
	b.offset_top = yer.y
	b.offset_right = yer.x + b.custom_minimum_size.x
	b.offset_bottom = yer.y + b.custom_minimum_size.y
	b.focus_mode = Control.FOCUS_NONE
	b.add_theme_font_size_override("font_size", 28)
	for s in ["normal", "hover", "pressed"]:
		var sb := StyleBoxFlat.new()
		sb.bg_color = Color(0.94, 0.49, 0.29, 0.95) if s == "pressed" else Color(0.10, 0.11, 0.12, 0.72)
		sb.set_corner_radius_all(24)
		b.add_theme_stylebox_override(s, sb)
	if f.is_valid():
		b.pressed.connect(f)
	if tut != "":
		b.button_down.connect(func(): _bas(tut))
		b.button_up.connect(func(): basili.erase(tut))
	cl.add_child(b)

func _bas(t: String) -> void:
	basili[t] = true
	if t == "zip":
		zipla = true
	elif t == "uc":
		havada = not havada
	elif t == "firlat" and govde is RigidBody3D:
		var f := -kam.global_transform.basis.z
		govde.freeze = false
		govde.apply_central_impulse((Vector3(f.x, 0, f.z).normalized() * 7 + Vector3.UP * 6) * govde.mass)
		govde.apply_torque_impulse(Vector3(randf_range(-1, 1), randf_range(-1, 1), randf_range(-1, 1)) * govde.mass * boy)
	elif t == "kaldir" and govde is RigidBody3D:
		govde.linear_velocity = Vector3.ZERO
		govde.angular_velocity = Vector3.ZERO
		govde.global_transform = Transform3D(Basis.IDENTITY, Vector3(govde.position.x, yuk / 2 + 0.05, govde.position.z))

func _eylem(n: String) -> void:
	eylem = n
	eylem_son = ap.get_animation(n).length

func _kapat() -> void:
	if OS.has_feature("web"):
		JavaScriptBridge.eval("(window.parent||window).postMessage('oyna-kapat','*')")
	else:
		get_tree().quit()

func _notification(w: int) -> void:
	if w == NOTIFICATION_WM_GO_BACK_REQUEST:
		_kapat()

func _ciz() -> void:
	var s := ui.size
	var m := kol_bas if kol_id >= 0 else Vector2(170, s.y - 200)
	ui.draw_circle(m, 108, Color(0.1, 0.11, 0.12, 0.45))
	ui.draw_arc(m, 108, 0, TAU, 48, Color(1, 1, 1, 0.35), 3.0, true)
	ui.draw_circle(m + kol * 78, 46, Color(0.94, 0.49, 0.29, 0.92) if kol_id >= 0 else Color(1, 1, 1, 0.55))

func _unhandled_input(e: InputEvent) -> void:
	if e is InputEventScreenTouch:
		if e.pressed:
			if kol_id < 0 and e.position.x < ui.size.x * 0.5 and e.position.y > ui.size.y * 0.45:
				kol_id = e.index
				kol_bas = e.position
				kol = Vector2.ZERO
			else:
				dokun[e.index] = e.position
		else:
			if e.index == kol_id:
				kol_id = -1
				kol = Vector2.ZERO
			dokun.erase(e.index)
	elif e is InputEventScreenDrag:
		if e.index == kol_id:
			kol = ((e.position - kol_bas) / 90.0).limit_length(1.0)
		elif dokun.has(e.index):
			if dokun.size() >= 2:
				var ob := Vector2.ZERO
				for i in dokun:
					if i != e.index:
						ob = dokun[i]
				var d0: float = (dokun[e.index] as Vector2).distance_to(ob)
				var d1: float = e.position.distance_to(ob)
				if d1 > 1.0:
					kam_uz = clamp(kam_uz * d0 / d1, 1.2, 40.0)
			else:
				kam_yaw -= e.relative.x * 0.006
				kam_pit = clamp(kam_pit + e.relative.y * 0.004, -0.1, 1.35)
			dokun[e.index] = e.position

func _tus() -> Vector2:
	var v := kol
	if Input.is_key_pressed(KEY_W) or Input.is_key_pressed(KEY_UP): v.y -= 1
	if Input.is_key_pressed(KEY_S) or Input.is_key_pressed(KEY_DOWN): v.y += 1
	if Input.is_key_pressed(KEY_A) or Input.is_key_pressed(KEY_LEFT): v.x -= 1
	if Input.is_key_pressed(KEY_D) or Input.is_key_pressed(KEY_RIGHT): v.x += 1
	return v.limit_length(1.0)

func _physics_process(dt: float) -> void:
	kosu = basili.has("kos") or Input.is_key_pressed(KEY_SHIFT)
	if Input.is_key_pressed(KEY_SPACE):
		zipla = true
	if tur in CANLI:
		_canli(dt)
	elif tur in ARAC:
		_arac(dt)
	elif tur in UCAN:
		_ucan(dt)
	elif tur == "gemi" or tur == "balik":
		_yuzen(dt)
	if govde and govde.position.y < -20:
		govde.position = Vector3(0, 2, 0)
	zipla = false

func _it(cb: CharacterBody3D) -> void:
	for i in cb.get_slide_collision_count():
		var c := cb.get_slide_collision(i)
		var o := c.get_collider()
		if o is RigidBody3D:
			(o as RigidBody3D).apply_impulse(-c.get_normal() * clamp(abs(hiz), 0.5, 14.0) * 1.1, c.get_position() - (o as Node3D).global_position)

func _canli(dt: float) -> void:
	var b := govde as CharacterBody3D
	var v := _tus()
	var ileri := Vector3(-sin(kam_yaw), 0, -cos(kam_yaw))
	var sag := Vector3(cos(kam_yaw), 0, -sin(kam_yaw))
	var ist := (sag * v.x - ileri * v.y)
	var uz: float = max(boy, yuk)
	var yh: float = uz * float(bilgi.get("yuru_hiz", 0.55))
	var kh: float = uz * float(bilgi.get("kos_hiz", 1.7))
	var hed: float = ist.length() * (kh if kosu or havada else yh)
	hiz = move_toward(hiz, hed, dt * uz * 3.2)
	if ist.length() > 0.08:
		yon = lerp_angle(yon, atan2(ist.x, ist.z), 1.0 - exp(-dt * 7.0))
	b.rotation.y = yon
	var on := Vector3(sin(yon), 0, cos(yon))
	if havada:
		dusey = move_toward(dusey, (yuk * 3.0 + 2.0 - b.position.y) * 1.2, dt * 6.0)
	elif b.is_on_floor():
		dusey = -0.5
		if zipla:
			dusey = 3.2 + uz * 0.9
	else:
		dusey -= 9.8 * dt * (0.45 if tur == "kus" else 1.0)
	b.velocity = on * hiz + Vector3.UP * dusey
	b.move_and_slide()
	_it(b)
	if eylem_son > 0:
		eylem_son -= dt
		_oynat(eylem)
		return
	if havada:
		_oynat(_klip("uc"), 1.0 + hiz / max(0.1, kh) * 0.4)
	elif hiz > yh * 1.25 and _klip("kos") != "":
		_oynat(_klip("kos"), clamp(hiz / kh, 0.6, 1.3))
	elif hiz > 0.06 * uz:
		_oynat(_klip("yuru"), clamp(hiz / yh, 0.4, 1.8))
	else:
		_oynat(_klip("bekle"))

func _arac(dt: float) -> void:
	var b := govde as CharacterBody3D
	var v := _tus()
	var ust: float = 26.0 if kosu else 15.0
	if tur == "tank" or tur == "tren":
		ust *= 0.45
	var gaz := -v.y
	if basili.has("fren"):
		hiz = move_toward(hiz, 0, dt * 22)
	elif abs(gaz) > 0.08:
		var h := gaz * (ust if gaz > 0 else ust * 0.4)
		hiz = move_toward(hiz, h, dt * (9.0 if sign(h) == sign(hiz) or abs(hiz) < 0.3 else 20.0))
	else:
		hiz = move_toward(hiz, 0, dt * 4.5)
	var don: float = -v.x * 0.55 * clamp(1.4 - abs(hiz) / 30.0, 0.35, 1.0)
	egim = lerp(egim, don, 1.0 - exp(-dt * 6.0))
	yon += hiz / max(1.0, boy * 0.62) * tan(egim) * dt
	var zn := b.get_floor_normal() if b.is_on_floor() else Vector3.UP
	var on := Vector3(sin(yon), 0, cos(yon))
	on = (on - zn * on.dot(zn)).normalized()
	var hb := Basis(zn.cross(on).normalized(), zn, on).orthonormalized()
	b.basis = b.basis.orthonormalized().slerp(hb, 1.0 - exp(-dt * 9.0))
	if b.is_on_floor():
		dusey = max(on.y * hiz, -0.5)
	else:
		dusey -= 9.8 * dt
	b.velocity = Vector3(on.x * hiz, dusey, on.z * hiz)
	var onc := b.position
	b.move_and_slide()
	_it(b)
	if b.is_on_wall() and b.position.distance_to(onc) < abs(hiz) * dt * 0.3:
		hiz *= 0.6
	# gövde yaylanması: virajda dışa, frende öne; iki tekerlekli içe yatar
	var yt: float = clamp(egim * hiz * (-0.11 if tur == "ikiteker" else 0.012), -0.75, 0.75)
	yatis = lerp(yatis, yt, 1.0 - exp(-dt * 5.0))
	kap.rotation = Vector3(0, 0, yatis)
	if abs(hiz) > 0.15:
		var tk: float = max(0.05, float(bilgi.get("teker_r", 0.33)) * boy)
		var kl := _klip("yuru")
		if kl != "":
			var tl: float = ap.get_animation(kl).length
			_oynat(kl, hiz / (TAU * tk) * tl)
	elif ap and ap.is_playing():
		ap.speed_scale = 0.0

func _ucan(dt: float) -> void:
	var b := govde as CharacterBody3D
	var v := _tus()
	var hl := tur == "heli"
	var ust: float = 9.0 if hl else 24.0
	hiz = move_toward(hiz, max(0.0, -v.y) * ust if not hl else -v.y * ust, dt * (7.0 if hl else 6.0))
	yon -= v.x * dt * (1.6 if hl else 1.0) * (1.0 if hl else clamp(hiz / 10.0, 0.25, 1.0))
	var kal := (1.0 if basili.has("yuk") else 0.0) - (1.0 if basili.has("alc") else 0.0)
	var kay: float = kal * (5.0 if hl else hiz * 0.45)
	if not hl and hiz < 9.0 and b.position.y > 0.1:
		kay -= (9.0 - hiz) * 0.6
	dusey = lerp(dusey, kay, 1.0 - exp(-dt * 2.5))
	b.velocity = Vector3(sin(yon) * hiz, dusey, cos(yon) * hiz)
	b.rotation.y = yon
	b.move_and_slide()
	_it(b)
	yatis = lerp(yatis, v.x * (0.25 if hl else 0.75) * (clamp(hiz / 8.0, 0.0, 1.0)), 1.0 - exp(-dt * 3.0))
	egim = lerp(egim, (hiz / ust * 0.22 if hl else -dusey / max(6.0, hiz)), 1.0 - exp(-dt * 3.0))
	kap.rotation = Vector3(egim, 0, yatis)
	kap.position.y = sin(Time.get_ticks_msec() * 0.002) * 0.08 if b.position.y > 0.3 else 0.0
	if ap and _klip("uc") != "":
		_oynat(_klip("uc"), 1.6 + abs(hiz) / ust)

func _yuzen(dt: float) -> void:
	var b := govde as CharacterBody3D
	var v := _tus()
	var ust: float = boy * (1.8 if kosu else 0.9)
	hiz = move_toward(hiz, -v.y * ust, dt * boy * 0.6)
	yon -= v.x * dt * 1.1 * clamp(abs(hiz) / max(0.1, boy * 0.4), 0.15, 1.0)
	b.position += Vector3(sin(yon), 0, cos(yon)) * hiz * dt
	var t := Time.get_ticks_msec() * 0.001
	b.rotation.y = yon
	b.position.y = -yuk * (0.16 if tur == "gemi" else 0.3) + sin(t * 1.3) * 0.05 * yuk
	kap.rotation = Vector3(sin(t * 0.9) * 0.03 - hiz / max(1.0, ust) * 0.05, 0, sin(t * 0.7) * 0.05 + v.x * 0.08)
	if tur == "balik":
		_oynat(_klip("kos") if kosu and _klip("kos") != "" else _klip("yuru"), 0.6 + abs(hiz) / max(0.1, boy))

func _process(dt: float) -> void:
	kareler += 1
	if kareler == 90:
		print("OYNA kare hizi ", Engine.get_frames_per_second())
	if govde == null:
		return
	var h := govde.global_position + Vector3.UP * (yuk * 0.55 if not (govde is RigidBody3D) else 0.0)
	# araçta ve uçanda kamera arkaya döner
	if (tur in ARAC or tur in UCAN or tur == "gemi" or tur == "balik") and dokun.is_empty() and abs(hiz) > 0.6:
		kam_yaw = lerp_angle(kam_yaw, yon + PI, 1.0 - exp(-dt * 1.6))
	var d := Vector3(sin(kam_yaw) * cos(kam_pit), sin(kam_pit), cos(kam_yaw) * cos(kam_pit))
	var p := h + d * kam_uz
	p.y = max(p.y, 0.25)
	kam.global_position = kam.global_position.lerp(p, 1.0 - exp(-dt * 9.0)) if kareler > 2 else p
	kam.look_at(h, Vector3.UP)
	ui.queue_redraw()
