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
var eni := 1.0
var su_mat: ShaderMaterial
var hiz := 0.0
var dusey := 0.0
var yon := 0.0
var egim := 0.0
var yatis := 0.0
var kol := Vector2.ZERO      # sanal kol, -1..1
var K := []                  # ekrandaki kontroller
var kam_mod := 0             # 0 takip, 1 uzak, 2 üstten, 3 içeriden
var isk: Skeleton3D
var tekerler := []           # {b, d, on, r, e, y}
var tek_aci := 0.0
var ray_aci := 0.0
var acik := {}
var gosterge: Label
var kosu := false
var zipla := false
var havada := false          # kuş / uçan
var eylem := ""
var eylem_son := 0.0
var kam_yaw := 0.6
var kam_pit := 0.32
var kam_uz := 1.0
var dokun := {}
var ui: Control
var yazi: Label
var kareler := 0
var dn                       # cansız nesnenin kendi denemesi (dene.gd)

func _ready() -> void:
	get_viewport().msaa_3d = Viewport.MSAA_2X
	_dunya()
	_model()
	_arayuz()
	_yerles()
	get_window().size_changed.connect(_yerles)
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
	kam.v_offset = 0.0
	add_child(kam)

func _zemin() -> void:
	var su := tur == "gemi"
	var dip := tur == "balik"
	var b := StaticBody3D.new()
	var c := CollisionShape3D.new()
	c.shape = WorldBoundaryShape3D.new()
	b.add_child(c)
	var m := MeshInstance3D.new()
	var p := PlaneMesh.new()
	p.size = Vector2(500, 500)
	m.mesh = p
	var sh := Shader.new()
	sh.code = "shader_type spatial;\nvarying vec3 w;\nuniform vec3 a:source_color;\nuniform vec3 b:source_color;\nuniform float su;\nuniform vec3 tk;\nuniform vec2 tr;\nvoid vertex(){w=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz;}\nfloat h(vec2 p){return fract(sin(dot(p,vec2(12.9,78.2)))*43758.5);}\nfloat n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.0-2.0*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}\nvoid fragment(){vec2 q=w.xz;if(tr.x>0.0){vec2 e=q-tk.xy;float c0=cos(tk.z),s0=sin(tk.z);e=vec2(e.x*c0-e.y*s0,e.x*s0+e.y*c0)/tr;if(dot(e,e)<1.0)discard;}float t=n(q*.25)*.6+n(q*1.7)*.28+n(q*9.0)*.12;if(su>.5){t=n(q*.5+TIME*.25)*.6+n(q*1.9-TIME*.4)*.4;}vec2 g=abs(fract(q/4.0+.5)-.5);float c=1.0-smoothstep(.0,.012,min(g.x,g.y));ALBEDO=mix(a,b,t)*(1.0-c*.10*(1.0-su));ROUGHNESS=mix(.95,.15,su);}"
	var sm := ShaderMaterial.new()
	sm.shader = sh
	sm.set_shader_parameter("a", Color(0.05, 0.22, 0.32) if su else (Color(0.42, 0.40, 0.28) if dip else Color(0.24, 0.33, 0.16)))
	sm.set_shader_parameter("b", Color(0.16, 0.42, 0.50) if su else (Color(0.66, 0.62, 0.44) if dip else Color(0.44, 0.50, 0.27)))
	sm.set_shader_parameter("su", 1.0 if su else 0.0)
	m.material_override = sm
	if su:
		su_mat = sm
		# teknenin içi için açılan deliğin altında ikinci su yüzeyi: dışarı taşan yer de su görünür
		var m2 := MeshInstance3D.new()
		m2.mesh = p
		m2.material_override = sm.duplicate()
		m2.position.y = -0.55
		add_child(m2)
	b.add_child(m)
	add_child(b)
	if su:
		_samandira()
		return
	var rn := RandomNumberGenerator.new()
	rn.seed = 7
	if dip:
		_deniz_dibi(rn)
		return
	if tur == "tren":
		_ray()
	# rampalar
	for i in (0 if tur == "tren" else 5):
		var r := StaticBody3D.new()
		var bm := BoxMesh.new()
		bm.size = Vector3(5, 0.4, 9)
		_kutu(r, bm, Color(0.60, 0.56, 0.50))
		var a := i * TAU / 5.0 + 0.63
		r.position = Vector3(sin(a) * 34, 0.85, cos(a) * 34)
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
		if tur == "tren" and d > 44 and d < 76:
			d += 40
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

func _samandira() -> void:
	for i in 14:
		var a := i * TAU / 14.0
		var m := MeshInstance3D.new()
		var k := CylinderMesh.new()
		k.top_radius = 0.25
		k.bottom_radius = 0.8
		k.height = 2.4
		m.mesh = k
		m.material_override = _mat(Color(0.82, 0.18, 0.12) if i % 2 else Color(0.94, 0.94, 0.9), 0.5)
		m.position = Vector3(sin(a) * (38 + (i % 3) * 14), 0.5, cos(a) * (38 + (i % 3) * 14))
		add_child(m)

func _deniz_dibi(rn: RandomNumberGenerator) -> void:
	var e: Environment = null
	for c in get_children():
		if c is WorldEnvironment:
			e = (c as WorldEnvironment).environment
	if e:
		e.background_mode = Environment.BG_COLOR
		e.background_color = Color(0.10, 0.38, 0.50)
		e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
		e.ambient_light_color = Color(0.55, 0.80, 0.90)
		e.ambient_light_energy = 0.45
		e.fog_light_color = Color(0.10, 0.38, 0.50)
		e.fog_density = 0.022
	for i in 60:
		var m := MeshInstance3D.new()
		var a := rn.randf() * TAU
		var d := rn.randf_range(6, 70)
		if i % 3 == 0:
			var s := SphereMesh.new()
			s.radius = rn.randf_range(0.5, 2.2)
			s.height = s.radius * 1.3
			s.radial_segments = 9
			s.rings = 5
			m.mesh = s
			m.material_override = _mat(Color(0.36, 0.37, 0.36))
		else:
			var y := CylinderMesh.new()
			y.top_radius = 0.02
			y.bottom_radius = 0.16
			y.height = rn.randf_range(1.5, 4.5)
			y.radial_segments = 5
			m.mesh = y
			m.position.y = y.height / 2
			m.material_override = _mat(Color(0.12, 0.42, 0.24).lerp(Color(0.60, 0.26, 0.34), rn.randf()))
		m.position += Vector3(sin(a) * d, 0, cos(a) * d)
		add_child(m)

const RAY_R := 60.0
func _ray() -> void:
	for y in [-0.72, 0.72]:
		var m := MeshInstance3D.new()
		var t := TorusMesh.new()
		t.inner_radius = RAY_R + y - 0.05
		t.outer_radius = RAY_R + y + 0.05
		t.rings = 160
		t.ring_segments = 6
		m.mesh = t
		m.position.y = 0.16
		m.material_override = _mat(Color(0.50, 0.50, 0.52), 0.35)
		add_child(m)
	var mm := MultiMesh.new()
	mm.transform_format = MultiMesh.TRANSFORM_3D
	var tr := BoxMesh.new()
	tr.size = Vector3(2.4, 0.14, 0.34)
	tr.material = _mat(Color(0.33, 0.25, 0.18))
	mm.mesh = tr
	mm.instance_count = 420
	for i in 420:
		var a := i * TAU / 420.0
		mm.set_instance_transform(i, Transform3D(Basis(Vector3.UP, a), Vector3(sin(a) * RAY_R, 0.05, cos(a) * RAY_R)))
	var mi := MultiMeshInstance3D.new()
	mi.multimesh = mm
	add_child(mi)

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
	if tur in CANLI or tur == "balik":
		hedef = clamp(float(bilgi.get("boyut", hedef)), 0.7, 9.0)
	var en: float = max(a.size.x, max(a.size.y, a.size.z))
	var o: float = hedef / max(0.0001, en)
	boy = a.size.z * o
	yuk = a.size.y * o
	eni = a.size.x * o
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
	isk = _bul(ic, "Skeleton3D") as Skeleton3D
	for t in bilgi.get("teker", []):
		var ad := str(t.k)
		if isk and isk.find_bone(ad) < 0:      # Godot adlardaki : ve / işaretlerini değiştirir
			ad = ad.replace(":", "_").replace("/", "_")
		var kay := {"b": isk.find_bone(ad) if isk else -1, "d": null, "on": bool(t.on), "r": max(0.03, float(t.r) * boy), "e": Vector3(t.e[0], t.e[1], t.e[2]).normalized(), "y": float(t.y)}
		if kay.b < 0:
			var dg := ic.find_child(ad, true, false) as Node3D
			if dg == null:
				continue
			kay.d = dg
			kay["q"] = dg.quaternion
		else:
			kay["q"] = isk.get_bone_rest(kay.b).basis.get_rotation_quaternion()
		tekerler.append(kay)
	print("OYNA tekerlek ", tekerler.size())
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
		dn = load("res://dene.gd").new()
		dn.a = self
		dn.tip = str(bilgi.get("dene", "incele"))
		var yuv: bool = dn.tip in ["top", "zar"]
		if yuv:
			var rb := RigidBody3D.new()
			rb.mass = 1.0
			rb.continuous_cd = true
			rb.angular_damp = 0.6
			var pm := PhysicsMaterial.new()
			pm.bounce = 0.55 if dn.tip == "top" else 0.25
			rb.physics_material_override = pm
			if dn.tip == "top" and min(eni, min(yuk, boy)) > max(eni, max(yuk, boy)) * 0.82:
				var ks := SphereShape3D.new()
				ks.radius = (eni + yuk + boy) / 6.0
				sk.shape = ks
			else:
				var l := []
				dn._yuzler(ic, l)
				var nk := PackedVector3Array()
				for m in l:
					# kabuk bütün köşelerden çıkarılır; bir bölümü alınırsa nesne yere gömülür
					var kb: ConvexPolygonShape3D = (m as MeshInstance3D).mesh.create_convex_shape(true, false)
					for v in kb.points:
						nk.append(v * o + tas.position - Vector3(0, yuk / 2, 0))
				var cv := ConvexPolygonShape3D.new()
				cv.points = nk
				sk.shape = cv
			kap.position.y = -yuk / 2
			rb.position = Vector3(0, yuk / 2 + 0.6, 0)
			govde = rb
		else:
			var bs := BoxShape3D.new()
			bs.size = a.size * o
			sk.shape = bs
			sk.position.y = yuk / 2
			govde = AnimatableBody3D.new()
		govde.add_child(sk)
		govde.add_child(kap)
	add_child(govde)
	kam_uz = max(boy, yuk) * (1.75 if tur in CANLI and boy > yuk * 0.8 else 1.25) + clamp(max(boy, yuk) * 1.6, 0.7, 2.6)
	if tur in ARAC or tur in UCAN or tur == "gemi":
		kam_yaw = PI          # araca arkadan bakarak başla
	if tur == "balik":
		govde.position.y = 2.5
	havada = tur in UCAN and false
	if dn:
		add_child(dn)
		dn.g = govde
		dn.kur()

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
	yazi = _etiket(cl, str(bilgi.get("ad", "Model")), 34, Vector2(28, 92))
	gosterge = _etiket(cl, "", 28, Vector2(28, 142))
	_ek("kapat", "bas", "Kapat", Vector2(1, 0), Vector2(-188, 84), Vector2(160, 76))
	_ek("kamera", "bas", "Bakış", Vector2(1, 0), Vector2(-188, 172), Vector2(160, 76))
	var y := -470.0             # sağdaki ek düğmeler buradan yukarı dizilir
	var ey: Array = bilgi.get("eylem", [])
	if tur == "araba" or tur == "ikiteker":
		_ek("cark", "cark", "", Vector2(0, 1), Vector2(28, -350), Vector2(290, 290))
		_ek("fren", "pedal", "FREN", Vector2(1, 1), Vector2(-316, -300), Vector2(134, 240))
		_ek("gaz", "pedal", "GAZ", Vector2(1, 1), Vector2(-164, -370), Vector2(134, 310))
		_ek("vites", "vites", "", Vector2(1, 1), Vector2(-316, -476), Vector2(286, 88)).v = 1.0
		_ek("kos", "bas", "Turbo", Vector2(0, 1), Vector2(28, -450), Vector2(138, 82))
		_ek("elfren", "bas", "El freni", Vector2(0, 1), Vector2(180, -450), Vector2(138, 82))
		y = -580.0
	elif tur == "tren":
		_ek("fren", "pedal", "FREN", Vector2(1, 1), Vector2(-164, -300), Vector2(134, 240))
		_ek("vites", "vites", "", Vector2(1, 1), Vector2(-316, -410), Vector2(286, 88)).v = 1.0
		_ek("guc", "surgu", "GÜÇ", Vector2(0, 1), Vector2(40, -430), Vector2(130, 370))
		y = -520.0
	elif tur == "tank":
		_ek("sol", "surgu", "SOL PALET", Vector2(0, 1), Vector2(40, -430), Vector2(150, 370)).geri = true
		_ek("sag", "surgu", "SAĞ PALET", Vector2(1, 1), Vector2(-190, -430), Vector2(150, 370)).geri = true
		K[-1].iki = true
		K[-2].iki = true
		y = -540.0
	elif tur == "ucak":
		_ek("kol", "kol", "YÖN", Vector2(0, 1), Vector2(40, -330), Vector2(260, 260))
		_ek("guc", "surgu", "GAZ", Vector2(1, 1), Vector2(-170, -430), Vector2(130, 370))
		_ek("fren", "pedal", "FREN", Vector2(1, 1), Vector2(-316, -220), Vector2(130, 160))
		y = -540.0
	elif tur == "heli":
		_ek("kol", "kol", "GİT", Vector2(0, 1), Vector2(40, -330), Vector2(260, 260))
		_ek("kol2", "surgu", "YÜKSEL", Vector2(1, 1), Vector2(-164, -400), Vector2(130, 340)).geri = true
		K[-1].iki = true
		_ek("donsol", "bas", "Sola dön", Vector2(1, 1), Vector2(-330, -400), Vector2(150, 92))
		_ek("donsag", "bas", "Sağa dön", Vector2(1, 1), Vector2(-330, -290), Vector2(150, 92))
		y = -510.0
	elif tur == "gemi":
		_ek("cark", "cark", "", Vector2(0, 1), Vector2(28, -350), Vector2(290, 290)).gemi = true
		_ek("guc", "surgu", "MAKİNE", Vector2(1, 1), Vector2(-180, -430), Vector2(140, 370)).iki = true
		y = -540.0
	elif tur == "balik":
		_ek("kol", "kol", "YÜZ", Vector2(0, 1), Vector2(40, -330), Vector2(260, 260))
		_ek("yuk", "bas", "Yukarı", Vector2(1, 1), Vector2(-190, -290), Vector2(160, 100))
		_ek("alc", "bas", "Aşağı", Vector2(1, 1), Vector2(-190, -170), Vector2(160, 100))
		_ek("kos", "bas", "Hızlan", Vector2(1, 1), Vector2(-364, -170), Vector2(160, 100))
		y = -400.0
	elif tur in CANLI:
		_ek("kol", "kol", "YÜRÜ", Vector2(0, 1), Vector2(40, -330), Vector2(260, 260))
		_ek("bak", "kol", "BAK", Vector2(1, 1), Vector2(-250, -280), Vector2(210, 210))
		if tur == "kus" and _klip("uc") != "":
			_ek("uc", "ac", "Uç / kon", Vector2(1, 1), Vector2(-250, -390), Vector2(210, 88))
			_ek("yuk", "bas", "Yüksel", Vector2(0, 1), Vector2(40, -440), Vector2(124, 82))
			_ek("alc", "bas", "Alçal", Vector2(0, 1), Vector2(176, -440), Vector2(124, 82))
		else:
			_ek("kos", "ac", "Koş" if tur in ["insan", "dort", "dino", "kus"] else "Hızlan", Vector2(1, 1), Vector2(-316, -390), Vector2(138, 88))
			if float(bilgi.get("sicra", 1.0)) > 0.0:
				_ek("zip", "bas", "Zıpla", Vector2(1, 1), Vector2(-168, -390), Vector2(138, 88))
			else:      # zıplamayan tür: tek düğme
				K[K.size() - 1].boyut = Vector2(286, 88)
				if bilgi.get("yavas", 0):
					K[K.size() - 1].ad = "Hızlan"
		y = -494.0
	else:
		y = dn.arayuz()
	for i in min(5 if tur in ["kapili", "yapi", "esya"] else 3, ey.size()):
		var n := str(ey[i])
		if ap and ap.has_animation(n):
			_ek("e:" + n, "bas", str(bilgi.get("gor", {}).get(n, n)), Vector2(1, 1), Vector2(-246, y), Vector2(216, 76))
			y -= 86

func _etiket(cl: CanvasLayer, t: String, b: int, p: Vector2) -> Label:
	var l := Label.new()
	l.add_theme_color_override("font_outline_color", Color(0.08, 0.1, 0.12, 0.92))
	l.add_theme_constant_override("outline_size", 9)
	l.add_theme_font_size_override("font_size", b)
	l.position = p
	l.text = t
	cl.add_child(l)
	return l

func _ek(id: String, tip: String, ad: String, cap: Vector2, yer: Vector2, boyut: Vector2) -> Dictionary:
	var k := {"id": id, "tip": tip, "ad": ad, "cap": cap, "yer": yer, "boyut": boyut, "p": -1, "v": 0.0, "k": Vector2.ZERO, "geri": tip in ["cark", "kol"], "iki": false, "bas_a": 0.0, "bas_v": 0.0, "gemi": false}
	K.append(k)
	return k

func _kr(k: Dictionary) -> Rect2:
	return Rect2(ui.size * (k.cap as Vector2) + (k.get("yt", k.yer) if yatay else k.yer as Vector2), k.boyut)

# Yatay ekran: düğmeler okunur boyda kalsın diye tuval 1600x900 olur; sağ üstteki iki düğme yan yana durur,
# sağda üst üste dizilen ve tepeye sığmayan düğmeler bir sütun sola geçer. Dikeyde eski düzen aynen kalır.
var yatay := false
func _yerles() -> void:
	var w := get_window()
	yatay = w.size.x > w.size.y
	var b := Vector2i(1600, 900) if yatay else Vector2i(720, 1280)
	if w.content_scale_size != b:
		w.content_scale_size = b
	var n := 0
	for k in K:
		k.erase("yt")
		if not yatay:
			continue
		if k.id == "kamera":
			k.yt = Vector2(-360, 84)
		elif k.cap == Vector2(1, 1) and k.yer.y < -724.0:
			k.yt = Vector2(-580, -724 + n * 96)
			n += 1
	ui.queue_redraw()

func _d(id: String) -> float:
	for k in K:
		if k.id == id:
			return 1.0 if k.tip in ["bas", "pedal"] and k.p >= 0 else float(k.v)
	return 0.0

func _kv(id: String) -> Vector2:
	for k in K:
		if k.id == id:
			return k.k
	return Vector2.ZERO

func _bas(t: String) -> void:
	if t == "kapat":
		_kapat()
	elif t == "kamera":
		kam_mod = (kam_mod + 1) % (3 if dn else 4)
	elif t == "zip":
		zipla = true
	elif t == "uc":
		havada = not havada
	elif t.begins_with("e:"):
		_eylem(t.substr(2))
	elif dn and (t.begins_with("d:") or t.begins_with("n:")):
		dn.bas_(t)

func _eylem(n: String) -> void:
	if tur in CANLI or tur == "balik":
		eylem = n
		eylem_son = ap.get_animation(n).length
		return
	# kapı, kapak, çekmece: ikinci dokunuşta geri kapanır
	ap.speed_scale = 1.0
	if acik.get(n, false):
		ap.play_backwards(n)
	else:
		ap.play(n)
	acik[n] = not acik.get(n, false)

func _kapat() -> void:
	if OS.has_feature("web"):
		JavaScriptBridge.eval("(window.parent||window).postMessage('oyna-kapat','*')")
	else:
		get_tree().quit()

func _notification(w: int) -> void:
	if w == NOTIFICATION_WM_GO_BACK_REQUEST:
		_kapat()

const KOYU := Color(0.10, 0.11, 0.12, 0.72)
const VURGU := Color(0.94, 0.49, 0.29, 0.95)
func _yz(p: Vector2, t: String, b: int, gen: float, r := Color.WHITE) -> void:
	var f := ThemeDB.fallback_font
	var w := f.get_string_size(t, HORIZONTAL_ALIGNMENT_LEFT, -1, b).x
	while w > gen and b > 15:
		b -= 1
		w = f.get_string_size(t, HORIZONTAL_ALIGNMENT_LEFT, -1, b).x
	ui.draw_string(f, p + Vector2(-w / 2, b * 0.36), t, HORIZONTAL_ALIGNMENT_LEFT, -1, b, r)

func _kutu2(r: Rect2, c: Color, y := 24) -> void:
	var sb := StyleBoxFlat.new()
	sb.bg_color = c
	sb.set_corner_radius_all(y)
	ui.draw_style_box(sb, r)

func _ciz() -> void:
	for k in K:
		var r := _kr(k)
		var m := r.get_center()
		var b: bool = k.p >= 0
		match str(k.tip):
			"bas":
				_kutu2(r, VURGU if b else KOYU)
				_yz(m, k.ad, 26, r.size.x - 18)
			"ac":
				_kutu2(r, VURGU if k.v > 0.5 else KOYU)
				_yz(m, k.ad, 26, r.size.x - 18)
			"pedal":
				var q := Rect2(r.position + Vector2(6, 10), r.size - Vector2(12, 10)) if b else r
				_kutu2(q, VURGU if b else Color(0.16, 0.17, 0.19, 0.85), 20)
				var n := int(q.size.y / 34)
				for i in n:
					ui.draw_line(q.position + Vector2(20, 22 + i * 34), q.position + Vector2(q.size.x - 20, 22 + i * 34), Color(1, 1, 1, 0.16), 7.0)
				_yz(m, k.ad, 28, r.size.x - 12)
			"vites":
				_kutu2(r, KOYU)
				var y := Rect2(r.position + Vector2(5 if k.v < 0 else r.size.x / 2, 5), Vector2(r.size.x / 2 - 5, r.size.y - 10))
				_kutu2(y, VURGU, 20)
				_yz(r.position + Vector2(r.size.x * 0.25, r.size.y / 2), "R", 40, 100)
				_yz(r.position + Vector2(r.size.x * 0.75, r.size.y / 2), "D", 40, 100)
			"kol":
				var R := r.size.x / 2
				ui.draw_circle(m, R, Color(0.1, 0.11, 0.12, 0.45))
				ui.draw_arc(m, R, 0, TAU, 48, Color(1, 1, 1, 0.35), 3.0, true)
				ui.draw_circle(m + (k.k as Vector2) * R * 0.62, R * 0.40, VURGU if b else Color(1, 1, 1, 0.55))
				_yz(m + (k.k as Vector2) * R * 0.62, k.ad, 20, R * 0.7, Color.WHITE if b else Color(0.1, 0.11, 0.12))
			"cark":
				var R2 := r.size.x / 2
				var a: float = k.v * 2.3
				var c := VURGU if b else Color(0.93, 0.93, 0.92, 0.92)
				ui.draw_circle(m, R2, Color(0.1, 0.11, 0.12, 0.35))
				if tur == "ikiteker":
					# gidon: iki tutamak ve ortada boğaz
					var g := Vector2.from_angle(a)
					var dk := Vector2(-g.y, g.x)
					for y in [-1.0, 1.0]:
						var bas: Vector2 = m + g * y * R2 * 0.18 + dk * R2 * 0.10
						var dir: Vector2 = m + g * y * R2 * 0.52 - dk * R2 * 0.16
						var uc: Vector2 = m + g * y * R2 * 0.94 + dk * R2 * 0.06
						ui.draw_line(m, bas, Color(0.45, 0.46, 0.48), 16.0, true)
						ui.draw_line(bas, dir, Color(0.45, 0.46, 0.48), 16.0, true)
						ui.draw_line(dir, uc, Color(0.45, 0.46, 0.48), 16.0, true)
						ui.draw_line(dir.lerp(uc, 0.25), uc, Color(0.10, 0.11, 0.12, 0.98), 34.0, true)
						ui.draw_circle(uc, 17, VURGU if b else Color(0.93, 0.93, 0.92, 0.92))
					ui.draw_circle(m, 34, Color(0.14, 0.15, 0.17, 0.98))
					ui.draw_arc(m, 34, 0, TAU, 32, c, 3.0, true)
					continue
				ui.draw_arc(m, R2 - 16, 0, TAU, 64, Color(0.10, 0.11, 0.12, 0.95), 30.0, true)
				ui.draw_arc(m, R2 - 16, 0, TAU, 64, c, 4.0, true)
				ui.draw_arc(m, R2 - 16, a - PI / 2 - 0.16, a - PI / 2 + 0.16, 12, VURGU, 30.0, true)
				for t in ([0.0, 1.0472, 2.0944, PI, 4.18879, 5.23599] if k.gemi else [0.0, PI / 2, PI]):
					var d := Vector2.from_angle(a + t)
					ui.draw_line(m + d * 30, m + d * (R2 - 28 if not k.gemi else R2 + 8), Color(0.10, 0.11, 0.12, 0.95), 24.0)
					ui.draw_line(m + d * 30, m + d * (R2 - 30 if not k.gemi else R2 + 4), Color(0.45, 0.46, 0.48, 0.9), 8.0)
				ui.draw_circle(m, 40, Color(0.14, 0.15, 0.17, 0.98))
				ui.draw_arc(m, 40, 0, TAU, 32, c, 3.0, true)
			"surgu":
				_kutu2(r, KOYU, 30)
				var ic := r.grow_individual(0, -52, 0, -16)
				ui.draw_line(Vector2(m.x, ic.position.y + 28), Vector2(m.x, ic.end.y - 28), Color(1, 1, 1, 0.25), 8.0)
				var o: float = (1.0 - k.v) / 2.0 if k.iki else 1.0 - k.v
				if k.iki:
					ui.draw_line(Vector2(m.x - 26, ic.get_center().y), Vector2(m.x + 26, ic.get_center().y), Color(1, 1, 1, 0.5), 4.0)
				var yy: float = lerp(ic.position.y + 28, ic.end.y - 28, o)
				_kutu2(Rect2(r.position.x + 16, yy - 27, r.size.x - 32, 54), VURGU if b else Color(0.92, 0.92, 0.91, 0.95), 18)
				_yz(Vector2(m.x, r.position.y + 28), k.ad, 21, r.size.x - 14)

func _dokun(k: Dictionary, p: Vector2, ilk: bool) -> void:
	var r := _kr(k)
	var m := r.get_center()
	match str(k.tip):
		"kol":
			k.k = ((p - m) / (r.size.x * 0.36)).limit_length(1.0)
		"cark":
			var a := (p - m).angle()
			if ilk:
				k.bas_a = a
				k.bas_v = k.v * 2.3
			else:
				k.bas_v = clamp(k.bas_v + wrapf(a - k.bas_a, -PI, PI), -2.3, 2.3)
				k.bas_a = a
				k.v = k.bas_v / 2.3
		"surgu":
			var o: float = clamp((p.y - r.position.y - 80) / (r.size.y - 124), 0.0, 1.0)
			k.v = 1.0 - 2.0 * o if k.iki else 1.0 - o
			if k.iki and abs(k.v) < 0.1:
				k.v = 0.0
		"vites":
			if ilk and abs(hiz) < 4.0:
				k.v = -1.0 if p.x < m.x else 1.0
		"ac":
			if ilk:
				k.v = 0.0 if k.v > 0.5 else 1.0

func _unhandled_input(e: InputEvent) -> void:
	# fare de parmak gibi çalışır (tarayıcıda dokunmatik ekranlı aygıtta fareyi motor kendisi çevirmiyor)
	if e is InputEventMouseButton and e.device != -1 and e.button_index == MOUSE_BUTTON_LEFT:
		var t := InputEventScreenTouch.new()
		t.index = 90
		t.pressed = e.pressed
		t.position = e.position
		e = t
	elif e is InputEventMouseMotion and e.device != -1 and (e.button_mask & MOUSE_BUTTON_MASK_LEFT):
		var s := InputEventScreenDrag.new()
		s.index = 90
		s.position = e.position
		s.relative = e.relative
		e = s
	if e is InputEventScreenTouch:
		if e.pressed:
			for i in range(K.size() - 1, -1, -1):
				var k: Dictionary = K[i]
				if k.p < 0 and _kr(k).grow(10).has_point(e.position):
					k.p = e.index
					_dokun(k, e.position, true)
					_bas(k.id)
					return
			dokun[e.index] = e.position
		else:
			for k in K:
				if k.p == e.index:
					k.p = -1
					if k.tip == "kol":
						k.k = Vector2.ZERO
			dokun.erase(e.index)
	elif e is InputEventScreenDrag:
		for k in K:
			if k.p == e.index:
				_dokun(k, e.position, false)
				return
		if dokun.has(e.index):
			if dokun.size() >= 2:
				var ob := Vector2.ZERO
				for i in dokun:
					if i != e.index:
						ob = dokun[i]
				var d0: float = (dokun[e.index] as Vector2).distance_to(ob)
				var d1: float = e.position.distance_to(ob)
				if d1 > 1.0:
					kam_uz = clamp(kam_uz * d0 / d1, max(boy, yuk) * 0.9 + 0.3, 40.0)
			else:
				kam_yaw -= e.relative.x * 0.006
				kam_pit = clamp(kam_pit + e.relative.y * 0.004, -0.1, 1.35)
			dokun[e.index] = e.position

func _tus() -> Vector2:
	var v := _kv("kol")
	if Input.is_key_pressed(KEY_W) or Input.is_key_pressed(KEY_UP): v.y -= 1
	if Input.is_key_pressed(KEY_S) or Input.is_key_pressed(KEY_DOWN): v.y += 1
	if Input.is_key_pressed(KEY_A) or Input.is_key_pressed(KEY_LEFT): v.x -= 1
	if Input.is_key_pressed(KEY_D) or Input.is_key_pressed(KEY_RIGHT): v.x += 1
	return v.limit_length(1.0)

func _physics_process(dt: float) -> void:
	kosu = _d("kos") > 0.5 or Input.is_key_pressed(KEY_SHIFT)
	if Input.is_key_pressed(KEY_SPACE):
		zipla = true
	for k in K:            # bırakılan direksiyon ve kollar ortaya döner
		if k.p < 0 and k.geri and k.tip in ["cark", "surgu"]:
			k.v = move_toward(k.v, 0.0, dt * 3.2)
	var bk := _kv("bak")
	kam_yaw -= bk.x * dt * 2.4
	kam_pit = clamp(kam_pit + bk.y * dt * 1.5, -0.9 if dn and dn.tip == "gez" and kam_mod == 0 else -0.1, 1.35)
	if tur in CANLI:
		_canli(dt)
	elif tur == "tren":
		_tren(dt)
	elif tur in ARAC:
		_arac(dt)
	elif tur in UCAN:
		_ucan(dt)
	elif tur == "gemi":
		_gemi(dt)
	elif tur == "balik":
		_balik(dt)
	elif dn:
		dn.adim(dt)
	if govde and govde.position.y < -20:
		govde.position = Vector3(0, 2, 0)
	zipla = false
	if tur in ["araba", "ikiteker", "tren", "tank", "ucak", "gemi"]:
		gosterge.text = str(int(round(abs(hiz) * 3.6))) + " km/sa" + ("  ·  " + ("R" if _d("vites") < 0 else "D") if tur in ["araba", "ikiteker", "tren"] else "") + ("  ·  " + str(int(govde.position.y)) + " m" if tur == "ucak" else "")
	elif tur == "heli":
		gosterge.text = str(int(govde.position.y)) + " m"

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
	var oh: float = uz * float(bilgi.get("orta_hiz", 0.0))
	if oh > 0.0 and not kosu and not havada and ist.length() > 0.82:      # çubuk sonuna kadar itilince tırıs
		hed = oh
	elif not kosu and not havada:
		hed = yh * min(1.0, ist.length() / 0.8)
	var iv: float = float(bilgi.get("ivme", 3.2))
	hiz = move_toward(hiz, hed, dt * uz * iv * (1.0 if hed > hiz else 1.6))
	if ist.length() > 0.08:
		yon = rotate_toward(yon, atan2(ist.x, ist.z), dt * float(bilgi.get("donus", 7.0)))
	# yürürken kamera yavaşça arkaya geçer; parmak ya da bakış kolu kullanılınca karışmaz
	if ist.length() > 0.08 and kam_mod != 3 and dokun.is_empty() and _kv("bak").length() < 0.08:
		var fark := wrapf(yon + PI - kam_yaw, -PI, PI)
		var ag: float = clamp(-v.y + abs(v.x) * 0.6, 0.0, 1.0)
		kam_yaw += clamp(fark, -1.2, 1.2) * ag * dt * 1.1
	b.rotation.y = yon - (PI / 2 if bilgi.get("yan", 0) else 0.0)      # yengeç yan yürür
	var on := Vector3(sin(yon), 0, cos(yon))
	if havada:
		var ds := _d("yuk") - _d("alc")
		dusey = move_toward(dusey, ds * uz * 1.6 if abs(ds) > 0.1 or b.position.y > yuk * 2.0 + 1.0 else (yuk * 3.0 + 2.0 - b.position.y) * 1.2, dt * 6.0)
	elif b.is_on_floor():
		dusey = -0.5
		if zipla and float(bilgi.get("sicra", 1.0)) > 0.0:
			dusey = float(bilgi.get("sicra", 3.2 + uz * 0.9))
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
	elif hiz > max(yh, oh) * 1.25 and _klip("kos") != "":
		_oynat(_klip("kos"), clamp(hiz / kh, 0.6, 1.3))
	elif oh > 0.0 and hiz > (yh + oh) * 0.5:
		_oynat(str(bilgi.get("orta", "")), clamp(hiz / oh, 0.7, 1.35))
	elif hiz > 0.06 * uz:
		_oynat(_klip("yuru"), clamp(hiz / yh, 0.4, 1.8))
	else:
		_oynat(_klip("bekle"))

func _teker(dt: float, dir: float) -> void:
	# tekerlekler gidilen yol kadar döner, öndekiler direksiyonla yön alır
	for t in tekerler:
		t.a = fposmod(float(t.get("a", 0.0)) + hiz * dt / float(t.r), TAU)
		var q := Quaternion(t.e, float(t.a) * float(t.y))
		if t.on and dir != 0.0:
			q = Quaternion(Vector3.UP, dir) * q
		if t.b >= 0:
			isk.set_bone_pose_rotation(t.b, (t.q as Quaternion) * q)
		elif t.d:
			(t.d as Node3D).quaternion = (t.q as Quaternion) * q

func _tren(dt: float) -> void:
	var ust := 16.0
	var y := 1.0 if _d("vites") >= 0 else -1.0
	var gu := _d("guc") + (1.0 if Input.is_key_pressed(KEY_W) else 0.0)
	if _d("fren") > 0.5:
		hiz = move_toward(hiz, 0, dt * 7.0)
	else:
		hiz = move_toward(hiz, gu * ust * y, dt * (2.4 if gu > 0.02 else 1.0))
	ray_aci += hiz / RAY_R * dt
	yon = ray_aci + PI / 2
	govde.position = Vector3(sin(ray_aci) * RAY_R, 0.2, cos(ray_aci) * RAY_R)
	govde.rotation = Vector3(0, yon, 0)
	_teker(dt, 0.0)
	_klip_sur()

func _klip_sur() -> void:
	if tekerler.size() > 0:
		return
	var kl := _klip("yuru")
	if abs(hiz) > 0.15 and kl != "":
		var tk: float = max(0.05, float(bilgi.get("teker_r", 0.33)) * boy)
		_oynat(kl, hiz / (TAU * tk) * ap.get_animation(kl).length)
	elif ap and ap.is_playing() and ap.current_animation == kl:
		ap.speed_scale = 0.0

func _arac(dt: float) -> void:
	var b := govde as CharacterBody3D
	var v := _tus()
	var ust: float = float(bilgi.get("ust", 20.0)) * (1.6 if kosu else 1.0)
	var kay := 0.0
	if tur == "tank":
		var l := _d("sol") - v.y + v.x
		var r := _d("sag") - v.y - v.x
		hiz = move_toward(hiz, clamp((l + r) / 2.0, -0.6, 1.0) * float(bilgi.get("palet", 9.0)), dt * 8.0)
		yon += clamp(r - l, -2.0, 2.0) * 0.55 * dt
		egim = 0.0
	else:
		var vt := 1.0 if _d("vites") >= 0 else -1.0
		var gaz: float = max(_d("gaz"), max(0.0, -v.y))
		if v.y > 0.1:              # klavyede geri tuşu
			gaz = v.y
			vt = -1.0
		var el := _d("elfren") > 0.5
		if _d("fren") > 0.5 or el:
			hiz = move_toward(hiz, 0, dt * (9.0 if el else 24.0))
		elif gaz > 0.05:
			var h := gaz * vt * (ust if vt > 0 else ust * 0.35)
			hiz = move_toward(hiz, h, dt * (8.0 if sign(h) == sign(hiz) or abs(hiz) < 0.3 else 20.0))
		else:
			hiz = move_toward(hiz, 0, dt * 2.6)
		var dr: float = clamp(_d("cark") + v.x, -1.0, 1.0)
		var don: float = -dr * 0.62 * clamp(1.35 - abs(hiz) / 34.0, 0.34, 1.0)
		egim = lerp(egim, don, 1.0 - exp(-dt * 10.0))
		yon += hiz / max(1.0, boy * 0.62) * tan(egim) * dt * (1.7 if el else 1.0)
		kay = clamp(egim * abs(hiz) * 0.05, -0.55, 0.55) if el else 0.0
	var zn := b.get_floor_normal() if b.is_on_floor() else Vector3.UP
	var on := Vector3(sin(yon), 0, cos(yon))
	on = (on - zn * on.dot(zn)).normalized()
	var yan := on.rotated(zn, kay)
	var hb := Basis(zn.cross(yan).normalized(), zn, yan).orthonormalized()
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
	_teker(dt, egim)
	_klip_sur()

func _ucan(dt: float) -> void:
	var b := govde as CharacterBody3D
	var v := _tus()
	if tur == "heli":
		var ds := _d("kol2") + (1.0 if Input.is_key_pressed(KEY_E) else 0.0) - (1.0 if Input.is_key_pressed(KEY_Q) else 0.0)
		yon += (_d("donsol") - _d("donsag")) * 1.3 * dt
		var yerde := b.position.y < 0.2 and ds <= 0.05
		var hd := Vector2.ZERO if yerde else Vector2(-v.x, -v.y) * 11.0
		kol = kol.lerp(hd, 1.0 - exp(-dt * 1.6))
		hiz = kol.length()
		dusey = lerp(dusey, ds * 6.0, 1.0 - exp(-dt * 2.5))
		var on := Vector3(sin(yon), 0, cos(yon))
		var so := Vector3(cos(yon), 0, -sin(yon))
		b.velocity = on * kol.y + so * kol.x + Vector3.UP * dusey
		b.rotation.y = yon
		b.move_and_slide()
		_it(b)
		kap.rotation = Vector3(kol.y / 11.0 * 0.26, 0, -kol.x / 11.0 * 0.28)
		if _klip("uc") != "":
			_oynat(_klip("uc"), 1.8 + abs(ds))
	else:
		var gu: float = clamp(_d("guc") + (1.0 if Input.is_key_pressed(KEY_SHIFT) else 0.0), 0.0, 1.0)
		var yerde2 := b.position.y < 0.35
		hiz = move_toward(hiz, gu * 34.0, dt * (5.0 if gu * 34.0 > hiz else 3.0))
		if _d("fren") > 0.5:
			hiz = move_toward(hiz, 0.0 if yerde2 else 13.0, dt * 12.0)
		var uc: float = clamp((hiz - 11.0) / 6.0, 0.0, 1.0)       # bu hızdan sonra kanat taşır
		yatis = lerp(yatis, v.x * 0.95 * uc, 1.0 - exp(-dt * 2.2))
		yon -= (v.x * 0.8 * clamp(hiz / 8.0, 0.0, 1.0) if yerde2 else yatis * 0.85) * dt
		var bur: float = -v.y * 0.55 * uc if not (yerde2 and v.y > 0) else 0.0
		egim = lerp(egim, bur, 1.0 - exp(-dt * 2.0))
		dusey = lerp(dusey, sin(egim) * hiz - (1.0 - uc) * (0.0 if yerde2 else 8.0), 1.0 - exp(-dt * 3.0))
		b.velocity = Vector3(sin(yon) * cos(egim) * hiz, dusey, cos(yon) * cos(egim) * hiz)
		b.rotation.y = yon
		b.move_and_slide()
		_it(b)
		kap.rotation = Vector3(-egim, 0, yatis)
		if yerde2:
			_teker(dt, clamp(-v.x, -1, 1) * 0.5)
		if _klip("uc") != "":
			_oynat(_klip("uc"), 0.4 + hiz / 14.0)

func _gemi(dt: float) -> void:
	var b := govde as CharacterBody3D
	var v := _tus()
	var ust: float = boy * 1.3
	var gu: float = clamp(_d("guc") - v.y, -1.0, 1.0)
	hiz = move_toward(hiz, gu * ust * (1.0 if gu > 0 else 0.45), dt * boy * 0.28)
	var dr: float = clamp(_d("cark") + v.x, -1.0, 1.0)
	egim = lerp(egim, dr, 1.0 - exp(-dt * 1.4))
	yon -= egim * dt * 0.75 * clamp(hiz / max(0.1, boy * 0.5), -1.0, 1.0)
	b.position += Vector3(sin(yon), 0, cos(yon)) * hiz * dt
	var t := Time.get_ticks_msec() * 0.001
	b.rotation.y = yon
	b.position.y = -min(yuk * 0.12, boy * 0.035) + sin(t * 1.3) * 0.008 * boy
	if su_mat:
		# açık teknelerin içi su dolu görünmesin
		su_mat.set_shader_parameter("tk", Vector3(b.position.x, b.position.z, yon))
		su_mat.set_shader_parameter("tr", Vector2(min(eni * 0.30, boy * 0.085), boy * 0.36))
	kap.rotation = Vector3(sin(t * 0.9) * 0.03 - hiz / max(1.0, ust) * 0.05, 0, sin(t * 0.7) * 0.05 - egim * 0.10 * clamp(hiz / ust, 0.0, 1.0))

func _balik(dt: float) -> void:
	var b := govde as CharacterBody3D
	var v := _tus()
	var uzm: float = max(boy, eni)
	var ust: float = uzm * float(bilgi.get("kos_hiz", 3.0) if kosu else bilgi.get("yuru_hiz", 1.3))
	var ileri := Vector3(-sin(kam_yaw), 0, -cos(kam_yaw))
	var sag := Vector3(cos(kam_yaw), 0, -sin(kam_yaw))
	var ist := sag * v.x - ileri * v.y
	hiz = move_toward(hiz, ist.length() * ust, dt * uzm * float(bilgi.get("ivme", 2.4)))
	if ist.length() > 0.08:
		var y0 := yon
		yon = rotate_toward(yon, atan2(ist.x, ist.z), dt * float(bilgi.get("donus", 3.0)))
		yatis = lerp(yatis, clamp(wrapf(yon - y0, -PI, PI) / dt * -0.12, -0.4, 0.4), 1.0 - exp(-dt * 4.0))
	else:
		yatis = lerp(yatis, 0.0, 1.0 - exp(-dt * 4.0))
	var ds := _d("yuk") - _d("alc")
	if (b.position.y > 16.0 and ds > 0) or (b.position.y < 0.3 and ds < 0):
		ds = 0.0
	dusey = lerp(dusey, ds * boy * 0.9 + (0.6 if b.position.y < 0.8 and ds >= 0 else 0.0), 1.0 - exp(-dt * 2.5))
	b.velocity = Vector3(sin(yon), 0, cos(yon)) * hiz + Vector3.UP * dusey
	b.rotation.y = yon
	b.move_and_slide()
	kap.rotation = Vector3(-clamp(dusey / max(0.5, ust), -0.6, 0.6) * 0.7, 0, yatis)
	if eylem_son > 0:
		eylem_son -= dt
		_oynat(eylem)
	else:
		_oynat(_klip("kos") if kosu and _klip("kos") != "" else _klip("yuru"), 0.55 + 0.5 * abs(hiz) / max(0.1, ust))

func _process(dt: float) -> void:
	kareler += 1
	if dn and dn.kamera(dt):
		ui.queue_redraw()
		return
	if kareler == 90:
		print("OYNA kare hizi ", Engine.get_frames_per_second())
	if govde == null:
		return
	var h := govde.global_position + Vector3.UP * (yuk * 0.55 if not (govde is RigidBody3D) else 0.0)
	# araçta ve uçanda kamera arkaya döner
	if (tur in ARAC or tur in UCAN or tur == "gemi") and dokun.is_empty() and abs(hiz) > 0.6:
		var gy := yon + (PI if hiz >= 0 or tur == "tank" else 0.0)
		kam_yaw = lerp_angle(kam_yaw, gy, 1.0 - exp(-dt * 2.2))
	kap.visible = not (kam_mod == 3 and (tur in CANLI or tur == "balik"))
	if kam_mod == 3 and not (govde is RigidBody3D):
		# içeriden: canlıda göz, araçta ön kaput hizası
		var cn := tur in CANLI or tur == "balik"
		var yy := (kam_yaw + PI) if cn else yon
		var bk := Vector3(sin(yy), -sin(kam_pit - 0.32) if cn else -0.06, cos(yy))
		var g := govde.global_position + Vector3.UP * yuk * (0.92 if tur == "insan" else 0.8) + Vector3(sin(yon), 0, cos(yon)) * boy * (0.12 if cn else 0.5)
		kam.global_position = g if kareler > 2 else g
		kam.look_at(g + bk, Vector3.UP)
		kam.v_offset = 0.0
		ui.queue_redraw()
		return
	var pit := 1.35 if kam_mod == 2 else kam_pit
	var uz: float = kam_uz * (1.9 if kam_mod == 1 else (1.7 if kam_mod == 2 else 1.0))
	var d := Vector3(sin(kam_yaw) * cos(pit), sin(pit), cos(kam_yaw) * cos(pit))
	var p := h + d * uz
	p.y = max(p.y, 0.3 + uz * 0.14)      # görüntü yukarı kaydırıldığı için kamera zeminin altına inmesin
	kam.global_position = kam.global_position.lerp(p, 1.0 - exp(-dt * 9.0)) if kareler > 2 else p
	kam.look_at(h, Vector3.UP)
	kam.v_offset = -uz * 0.13     # alttaki düğmeler modelin üstüne gelmesin
	ui.queue_redraw()
