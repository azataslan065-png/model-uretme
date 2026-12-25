extends Node
# Cansız nesnenin kendi kullanımını deneten bölüm: kılıç savrulur, bardak dolup dökülür, lamba yanar, top şutlanır…
var a                        # ana.gd
var tip := "incele"
var g: Node3D                # nesnenin gövdesi (tabanı y=0)
var pv: Node3D               # elde tutulan nesnede sap noktası
var gec := 0.0
var gun: DirectionalLight3D
var ortam: Environment
var gece := false
var donuyor := false
var kaldir := 0.0
var kaldir_h := 0.0
var isiklar := []
var yanik := false
var ses: AudioStreamPlayer
var sarki := []
var sarki_t := 0.0
var tini := "tel"
var tut := 0.0               # titreme
var dolu := 0.0
var akis: CPUParticles3D
var dokme: CPUParticles3D
var doluyor := 0.0
var atilan := []
var isir := []
var isir_n := PackedVector3Array()
var sm := []
var ruzgar := 0.0
var ruz_h := 0.0
var buyu := 1.0
var buyu_h := 1.0
var bas: Node3D
var takili := 1.0
var takili_h := 1.0
var savur_t := -1.0
var savur_tip := 0
var vurdu := false
var adim_t := -1.0
var adim_ok := false
var goz := Vector3.ZERO
var bakis := false
var maske: ColorRect
var alarm := false
var tik := false
var say := 0
var kare: ColorRect
var dik := 0.0
var top_: RigidBody3D
var kale := []
const RENK := [Color(0.83, 0.29, 0.22), Color(0.21, 0.50, 0.71), Color(0.90, 0.69, 0.20), Color(0.30, 0.60, 0.38)]

func kur() -> void:
	tini = str(a.bilgi.get("tini", "tel"))
	for c in a.get_children():
		if c is DirectionalLight3D:
			gun = c
		elif c is WorldEnvironment:
			ortam = (c as WorldEnvironment).environment
	ses = AudioStreamPlayer.new()
	ses.max_polyphony = 8
	ses.volume_db = -7.0
	add_child(ses)
	match tip:
		"top":
			a.kam_yaw = 0.0
			_kale()
		"zar":
			a.kam_uz *= 1.35
		"satranc":
			_satranc_kur()
		"savur", "yay", "kalkan":
			a.kam_yaw = PI - 0.45
			a.yon = 0.0
			if tip == "savur":
				_sap()
			if tip != "kalkan":
				_hedef()
		"giy":
			_manken()
		"isik", "yanma", "ekran":
			_isik_kur()
			gece = true
			_gece()
		"kap":
			akis = _parca(Color(0.45, 0.72, 0.92, 0.85), 130, 0.5)
			akis.direction = Vector3.DOWN
			akis.spread = 1.5
			akis.initial_velocity_min = 1.2
			akis.initial_velocity_max = 1.5
			akis.position = Vector3(0, a.yuk * 1.55, 0)
			g.add_child(akis)
			dokme = _parca(Color(0.45, 0.72, 0.92, 0.85), 260, 1.0)
			(dokme.mesh as SphereMesh).radius = 0.045
			(dokme.mesh as SphereMesh).height = 0.10
			dokme.direction = Vector3(0, 0, 1)
			dokme.spread = 5.0
			dokme.initial_velocity_min = 0.7
			dokme.initial_velocity_max = 1.1
			a.add_child(dokme)
		"puskur":
			dokme = _parca(Color(0.93, 0.95, 0.97, 0.75) if a.yuk < 3 else Color(0.5, 0.75, 0.92, 0.8), 260, 1.3)
			dokme.direction = Vector3(0, 0.12, 1)
			dokme.spread = 9.0
			dokme.initial_velocity_min = 5.0
			dokme.initial_velocity_max = 7.0
			dokme.position = Vector3(0, a.yuk * 0.72, a.boy * 0.5)
			g.add_child(dokme)
		"mobilya":
			_ag_carpma()
		"yemek", "bitki":
			_govde_malz()
			if tip == "yemek":
				_isir_nokta()
		"gez":
			_gez_bas()
		"bakma":
			maske = _perde("shader_type canvas_item;uniform float en=0.5;uniform float cift=0.0;void fragment(){vec2 p=(UV-vec2(.5,.42))*vec2(en,1.0);float r=en*mix(.46,.30,cift),d=min(length(p-vec2(cift*en*.18,0.0)),length(p+vec2(cift*en*.18,0.0)));COLOR=vec4(0,0,0,smoothstep(r*.96,r,d));}")
			if "dürbün" in str(a.bilgi.get("ad", "")).to_lower():
				maske.material.set_shader_parameter("cift", 1.0)
			maske.visible = false
			kare = _perde("shader_type canvas_item;uniform float k=0.0;void fragment(){COLOR=vec4(1,1,1,k);}")

# ---- yardımcılar ----
func _perde(kod: String) -> ColorRect:
	var cl := CanvasLayer.new()
	cl.layer = 0
	a.add_child(cl)
	var r := ColorRect.new()
	r.set_anchors_preset(Control.PRESET_FULL_RECT)
	r.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var s := Shader.new()
	s.code = kod
	var m := ShaderMaterial.new()
	m.shader = s
	r.material = m
	cl.add_child(r)
	return r

func _parca(c: Color, n: int, om: float) -> CPUParticles3D:
	var p := CPUParticles3D.new()
	p.emitting = false
	p.amount = n
	p.lifetime = om
	p.local_coords = false
	var b := SphereMesh.new()
	b.radius = 0.028
	b.height = 0.06
	b.radial_segments = 6
	b.rings = 3
	var m := StandardMaterial3D.new()
	m.albedo_color = c
	m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	m.roughness = 0.2
	b.material = m
	p.mesh = b
	p.gravity = Vector3(0, -7, 0)
	return p

func _yuzler(n: Node, l: Array) -> void:
	if n is MeshInstance3D and (n as MeshInstance3D).mesh:
		l.append(n)
	for c in n.get_children():
		_yuzler(c, l)

func _ag_carpma() -> void:
	var l := []
	_yuzler(a.kap, l)
	for c in g.get_children():
		if c is CollisionShape3D:
			c.queue_free()
	for m in l:
		var c := CollisionShape3D.new()
		var s: ConcavePolygonShape3D = (m as MeshInstance3D).mesh.create_trimesh_shape()
		s.backface_collision = true
		c.shape = s
		g.add_child(c)
		c.global_transform = (m as MeshInstance3D).global_transform

func _kutu(b: Vector3, r: Color, p: Vector3, kutle := 3.0) -> RigidBody3D:
	var k := RigidBody3D.new()
	var m := BoxMesh.new()
	m.size = b
	a._kutu(k, m, r)
	k.mass = kutle
	k.position = p
	a.add_child(k)
	return k

func _bilye(r: float, c: Color, p: Vector3, kutle := 0.6) -> RigidBody3D:
	var k := RigidBody3D.new()
	var mi := MeshInstance3D.new()
	var s := SphereMesh.new()
	s.radius = r
	s.height = r * 2
	mi.mesh = s
	mi.material_override = a._mat(c, 0.5)
	k.add_child(mi)
	var cs := CollisionShape3D.new()
	var ss := SphereShape3D.new()
	ss.radius = r
	cs.shape = ss
	k.add_child(cs)
	k.mass = kutle
	k.continuous_cd = true
	var pm := PhysicsMaterial.new()
	pm.bounce = 0.35
	k.physics_material_override = pm
	k.position = p
	a.add_child(k)
	atilan.append(k)
	if atilan.size() > 14:
		var e: Node = atilan.pop_front()
		if is_instance_valid(e):
			e.queue_free()
	return k

# çalma halkası: nesnenin üstünden dışa açılıp sönen iki yay
func _halka() -> void:
	for i in 2:
		var m := MeshInstance3D.new()
		var t := TorusMesh.new()
		t.inner_radius = 0.93
		t.outer_radius = 1.0
		t.rings = 40
		t.ring_segments = 6
		var mt := StandardMaterial3D.new()
		mt.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
		mt.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
		mt.albedo_color = Color(1.0, 0.72, 0.30, 0.0)
		t.material = mt
		m.mesh = t
		m.rotation.x = PI / 2
		m.position = Vector3(0, a.yuk * 0.55, 0)
		var r0: float = max(a.eni, a.yuk) * 0.5
		m.scale = Vector3.ONE * r0
		g.add_child(m)
		var w := m.create_tween()
		w.tween_interval(0.02 + i * 0.3)
		w.tween_property(mt, "albedo_color:a", 0.85, 0.05)
		w.tween_property(m, "scale", Vector3.ONE * r0 * 1.9, 0.75)
		w.parallel().tween_property(mt, "albedo_color:a", 0.0, 0.75)
		w.tween_callback(m.queue_free)

func _ok_mesh(k: Node3D, c: Color, b: float) -> void:
	# gerçek dart oku: ince uç, metal gövde, sap ve dört kanat; ucu -z yönünde, nokta kökende
	for e in [[0.0, 0.010, 0.22, 0.11, Color(0.78, 0.80, 0.83)], [0.035, 0.035, 0.34, 0.39, Color(0.55, 0.57, 0.60)], [0.016, 0.016, 0.30, 0.71, c]]:
		var m := MeshInstance3D.new()
		var s := CylinderMesh.new()
		s.bottom_radius = e[0] * b
		s.top_radius = e[1] * b
		s.height = e[2] * b
		s.radial_segments = 10
		m.mesh = s
		m.material_override = a._mat(e[4], 0.35)
		m.rotation.x = PI / 2
		m.position.z = e[3] * b
		k.add_child(m)
	for i in 2:
		var f := MeshInstance3D.new()
		var q := BoxMesh.new()
		q.size = Vector3(0.24, 0.012, 0.26) * b
		f.mesh = q
		f.material_override = a._mat(c, 0.6)
		f.rotation.z = i * PI / 2 + PI / 4
		f.position.z = 0.85 * b
		k.add_child(f)

func _temizle() -> void:
	for e in atilan:
		if is_instance_valid(e):
			e.queue_free()
	atilan.clear()

# kısa ses üretir: frekans, süre, tını
func _cal(f: float, sn := 0.7, t := "", siddet := 0.6) -> void:
	if t == "":
		t = tini
	var hz := 22050
	var n := int(sn * hz)
	var d := PackedByteArray()
	d.resize(n * 2)
	var rs := 1234
	var s1 := 0.0
	for i in n:
		var x := float(i) / hz
		var w := TAU * f * x
		var v := 0.0
		match t:
			"tel": v = (sin(w) + 0.5 * sin(2 * w) * exp(-x * 5) + 0.3 * sin(3 * w) * exp(-x * 8) + 0.15 * sin(5 * w) * exp(-x * 12)) * exp(-x * 3.6)
			"tus": v = (sin(w) + 0.35 * sin(2 * w) + 0.12 * sin(4 * w) * exp(-x * 9)) * exp(-x * 2.8)
			"nefes": v = (sin(w) + 0.6 * sin(2 * w) + 0.45 * sin(3 * w) + 0.25 * sin(4 * w)) * 0.55 * min(1.0, x * 25) * min(1.0, (sn - x) * 14)
			"vurma":
				rs = (rs * 1103515245 + 12345) & 0x7fffffff
				var gr := float(rs) / 0x3fffffff - 1.0
				v = sin(TAU * f * 0.5 * (x + 0.05 * (1.0 - exp(-x * 30)))) * exp(-x * 9) + gr * exp(-x * 32) * 0.55
			"zil": v = (sin(w) + 0.6 * sin(w * 1.34)) * (0.5 + 0.5 * sign(sin(TAU * 22 * x))) * 0.6 * min(1.0, (sn - x) * 20)
			"cirp":
				rs = (rs * 1103515245 + 12345) & 0x7fffffff
				s1 = lerp(s1, float(rs) / 0x3fffffff - 1.0, clamp(f / 4000.0, 0.02, 1.0))
				v = s1 * 1.6 * exp(-x * 7)
		d.encode_s16(i * 2, int(clamp(v * siddet, -1.0, 1.0) * 32000 * min(1.0, i / 60.0)))
	var w2 := AudioStreamWAV.new()
	w2.format = AudioStreamWAV.FORMAT_16_BITS
	w2.mix_rate = hz
	w2.data = d
	ses.stream = w2
	ses.play()

func _gece() -> void:
	gun.light_energy = 0.05 if gece else 0.62
	var s: ProceduralSkyMaterial = ortam.sky.sky_material
	s.sky_top_color = Color(0.02, 0.03, 0.07) if gece else Color(0.30, 0.50, 0.78)
	s.sky_horizon_color = Color(0.06, 0.08, 0.13) if gece else Color(0.74, 0.82, 0.88)
	s.ground_horizon_color = Color(0.05, 0.06, 0.08) if gece else Color(0.70, 0.76, 0.76)
	s.ground_bottom_color = Color(0.03, 0.03, 0.03) if gece else Color(0.30, 0.34, 0.30)
	ortam.fog_light_color = s.sky_horizon_color
	ortam.ambient_light_energy = 0.55 if gece else 0.16

func _isik_kur() -> void:
	var ad := str(a.bilgi.get("ad", "")).to_lower()
	var r := Color(1.0, 0.86, 0.62)
	var p := Vector3(0, a.yuk * 0.8, 0)
	if tip == "yanma":
		r = Color(1.0, 0.48, 0.16)
		p = Vector3(0, a.yuk * 0.35, a.boy * 0.52)
	elif tip == "ekran":
		r = Color(0.55, 0.75, 1.0)
		p = Vector3(0, a.yuk * 0.55, a.boy * 0.75)
	if "el feneri" in ad:
		var s := SpotLight3D.new()
		s.spot_range = 24
		s.spot_angle = 24
		s.position = Vector3(0, a.yuk * 0.5, a.boy * 0.5)
		s.rotation.y = PI
		s.shadow_enabled = true
		isiklar.append(s)
	else:
		for q in ([p] if tip != "isik" else [p, Vector3(0, a.yuk * 0.6, max(a.boy, a.eni) * 0.8 + 0.2)]):
			var o := OmniLight3D.new()
			o.omni_range = max(a.yuk, a.boy) * 4.0 + 4.0
			o.position = q
			isiklar.append(o)
	for o in isiklar:
		o.light_color = r
		o.light_energy = 0.0
		g.add_child(o)
	if tip == "yanma" and not "soba" in ad and not "fırın" in ad:
		dokme = _parca(Color(1.0, 0.55, 0.12, 0.8), 90, 0.5)
		(dokme.mesh as SphereMesh).radius = 0.016
		(dokme.mesh as SphereMesh).height = 0.05
		dokme.direction = Vector3.UP
		dokme.spread = 14.0
		dokme.gravity = Vector3(0, 1.6, 0)
		dokme.initial_velocity_min = 0.3
		dokme.initial_velocity_max = 0.8
		dokme.emission_shape = CPUParticles3D.EMISSION_SHAPE_BOX
		dokme.emission_box_extents = Vector3(a.eni * 0.14, 0.02, 0.03)
		dokme.position = Vector3(0, a.yuk * 0.98, 0) if "ocak" in ad else Vector3(0, a.yuk * 0.28, a.boy * 0.48)
		(dokme.mesh.material as StandardMaterial3D).shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
		g.add_child(dokme)

func _kale() -> void:
	for x in [-3.6, 3.6]:
		var s := StaticBody3D.new()
		var m := BoxMesh.new()
		m.size = Vector3(0.14, 2.4, 0.14)
		a._kutu(s, m, Color(0.95, 0.95, 0.94))
		s.position = Vector3(x, 1.2, -11)
		a.add_child(s)
	var u := StaticBody3D.new()
	var um := BoxMesh.new()
	um.size = Vector3(7.34, 0.14, 0.14)
	a._kutu(u, um, Color(0.95, 0.95, 0.94))
	u.position = Vector3(0, 2.45, -11)
	a.add_child(u)
	if "bovling" in str(a.bilgi.get("ad", "")).to_lower():
		_lobut()

func _lobut() -> void:
	for k in kale:
		if is_instance_valid(k):
			k.queue_free()
	kale.clear()
	for s in 4:
		for i in s + 1:
			kale.append(_kutu(Vector3(0.24, 1.0, 0.24), Color(0.96, 0.95, 0.92), Vector3((i - s / 2.0) * 0.75, 0.5, -7.0 - s * 0.62), 0.5))

func _hedef() -> void:
	for k in kale:
		if is_instance_valid(k):
			k.queue_free()
	kale.clear()
	var uz: float = max(a.yuk, max(a.boy, a.eni))
	var z := uz * 0.75 + 0.75 if tip == "savur" else 8.0
	var o: Vector3 = g.position + Vector3(sin(a.yon), 0, cos(a.yon)) * z
	for y in 3:
		for x in 2:
			var b := 0.55
			var yn := Vector3(cos(a.yon), 0, -sin(a.yon))
			var k := _kutu(Vector3.ONE * b, RENK[(x + y) % 4], o + yn * (x - 0.5) * (b + 0.03) + Vector3.UP * (b / 2 + y * (b + 0.01)), 1.4)
			k.rotation.y = a.yon
			kale.append(k)

func _sap() -> void:
	var t: Dictionary = a.bilgi.get("sap", {"eksen": 1, "uc": -1})
	var e := int(t.get("eksen", 1))
	var ek := Vector3.ZERO
	ek[e] = 1.0
	var uz: float = [a.eni, a.yuk, a.boy][e]
	var sap: Vector3 = Vector3(0, a.yuk / 2, 0) + ek * float(t.get("uc", -1)) * uz * 0.42
	var uca: Vector3 = -ek * float(t.get("uc", -1))
	var R := Basis.IDENTITY
	if uca.dot(Vector3.UP) < -0.99:
		R = Basis(Vector3(0, 0, 1), PI)
	elif uca.dot(Vector3.UP) < 0.99:
		R = Basis(Quaternion(uca, Vector3.UP))
	pv = Node3D.new()
	g.add_child(pv)
	a.kap.reparent(pv, false)
	# yassı yüzü bakana dönsün: ince kenarından bakınca kılıç görünmez
	var ince := Vector3.ZERO
	var enk := 1e9
	for i in 3:
		if i != e and [a.eni, a.yuk, a.boy][i] < enk:
			enk = [a.eni, a.yuk, a.boy][i]
			ince = Vector3.ZERO
			ince[i] = 1.0
	ince = R * ince
	R = Basis(Vector3.UP, 0.35 - atan2(ince.x, ince.z)) * R
	a.kap.transform = Transform3D(R, -(R * sap))
	pv.position = Vector3(0, 0.75, 0)
	a.yuk = uz + 0.5
	a.boy = min(a.boy, uz * 0.4) if e == 2 else a.boy
	a.eni = min(a.eni, uz * 0.4) if e == 0 else a.eni
	a.kam_uz = uz * 1.35 + 1.7
	for c in g.get_children():
		if c is CollisionShape3D:
			c.queue_free()

func _manken() -> void:
	bas = Node3D.new()
	var y := str(a.bilgi.get("giy", "ust"))
	var oran: float = {"ust": 0.40, "bas": 0.38, "goz": 0.46, "yuz": 0.40}.get(y, 0.4)
	for w in ["kovboy", "fötr", "hasır", "balıkçı", "napolyon", "silindir", "soytarı"]:      # geniş kenarlı şapka
		if w in str(a.bilgi.get("ad", "")).to_lower():
			oran = 0.27
	var R: float = oran * max(a.eni, 0.5)
	var ten := Color(0.42, 0.36, 0.31)
	var k := MeshInstance3D.new()
	var s := SphereMesh.new()
	s.radius = R
	s.height = R * 2.55
	k.mesh = s
	k.material_override = a._mat(ten, 0.7)
	bas.add_child(k)
	var bu := MeshInstance3D.new()
	var bs := SphereMesh.new()
	bs.radius = R * 0.13
	bs.height = R * 0.42
	bu.mesh = bs
	bu.material_override = k.material_override
	bu.position = Vector3(0, -R * 0.12, R * 0.98)
	bas.add_child(bu)
	var by := MeshInstance3D.new()
	var bc := CylinderMesh.new()
	bc.top_radius = R * 0.46
	bc.bottom_radius = R * 0.6
	bc.height = R * 1.4
	by.mesh = bc
	by.material_override = k.material_override
	by.position.y = -R * 1.65
	var om := MeshInstance3D.new()
	var oc := SphereMesh.new()
	oc.radius = R * 2.0
	oc.height = R * 1.5
	om.mesh = oc
	om.material_override = a._mat(Color(0.30, 0.34, 0.38), 0.9)
	om.position.y = -R * 2.5
	a.add_child(by)
	a.add_child(om)
	bas.position.y = R * 3.1
	by.position.y += bas.position.y
	om.position.y += bas.position.y
	a.add_child(bas)
	g.reparent(bas, false)
	for c in g.get_children():
		if c is CollisionShape3D:
			c.queue_free()
	var p := Vector3.ZERO
	match y:
		"ust": p = Vector3(0, R * 0.74, 0)
		"bas": p = Vector3(0, R * 1.36 - a.yuk, 0)
		"goz": p = Vector3(0, R * 0.12 - a.yuk / 2, R * 1.02 - a.boy * 0.5 + R * 0.10)
		"yuz": p = Vector3(0, -a.yuk * 0.5, R * 1.04 - a.boy * 0.5 + R * 0.16)
	g.position = p
	goz = p
	a.kam_uz *= 1.25

func _govde_malz() -> void:
	var l := []
	_yuzler(a.kap, l)
	var s := Shader.new()
	s.code = "shader_type spatial;render_mode cull_disabled;uniform sampler2D t:source_color;uniform vec4 c:source_color=vec4(1.0);uniform float dk=0.0;uniform vec4 b[8];uniform float ru=0.0;uniform float yk=1.0;uniform vec3 ic:source_color=vec3(.93,.80,.55);uniform float al=0.0;varying vec3 w;void vertex(){vec3 p=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz;w=p;if(ru>0.0){float h=clamp(p.y/yk,0.0,1.6);vec3 d=vec3(sin(TIME*2.1+p.x*.9+p.z*.6)*.09+.05,0.0,sin(TIME*1.7+p.z*1.1)*.05)*h*h*ru*yk;d+=vec3(sin(TIME*7.0+p.y*9.0+p.x*5.0),0.0,cos(TIME*6.0+p.z*7.0))*.006*h*ru*yk;VERTEX+=(inverse(MODEL_MATRIX)*vec4(d,0.0)).xyz;}}void fragment(){for(int i=0;i<8;i++)if(b[i].w>0.0&&distance(w,b[i].xyz)<b[i].w)discard;vec4 r=dk>.5?texture(t,UV)*c:c*COLOR;if(al>.5&&r.a<.5)discard;ALBEDO=r.rgb;if(!FRONT_FACING&&al<.5&&ru==0.0&&b[0].w>0.0){ALBEDO=ic;EMISSION=ic*.22;NORMAL=-NORMAL;}ROUGHNESS=.8;}"
	for m in l:
		var mi := m as MeshInstance3D
		for i in mi.mesh.get_surface_count():
			var e := mi.get_active_material(i) as BaseMaterial3D
			var q := ShaderMaterial.new()
			q.shader = s
			if e:
				q.set_shader_parameter("c", e.albedo_color)
				if e.albedo_texture:
					q.set_shader_parameter("t", e.albedo_texture)
					q.set_shader_parameter("dk", 1.0)
				if e.transparency != BaseMaterial3D.TRANSPARENCY_DISABLED:
					q.set_shader_parameter("al", 1.0)
			q.set_shader_parameter("yk", max(0.1, a.yuk))
			mi.set_surface_override_material(i, q)
			sm.append(q)

func _isir_yaz() -> void:
	var v := []
	for i in 8:
		v.append(isir[i] if i < isir.size() else Vector4.ZERO)
	for m in sm:
		m.set_shader_parameter("b", v)

func _gez_bas() -> void:
	goz = Vector3(0, 0, a.boy * 0.5 + clamp(max(a.eni * 1.9, a.yuk * 1.15), 2.0, 26.0))
	a.kam_yaw = 0.0
	a.kam_pit = 0.0

# ---- düğmeler ----
func arayuz() -> float:
	var y := -170.0
	var D := {
		"top": [["d:sut", "Şut"], ["d:zip", "Zıplat"], ["d:bas", "Başa al"]],
		"zar": [["d:zar", "Zar at"]],
		"basket": [["d:at", "Basket at"], ["d:sil", "Topları topla"]],
		"dart": [["d:at", "Ok at"], ["d:sil", "Okları topla"]],
		"satranc": [["d:hamle", "Hamle yap"], ["d:bastan", "Baştan diz"], ["d:cevir", "Kendi dönsün"]],
		"savur": [["d:savur", "Savur"], ["d:vur", "Yukarıdan vur"], ["d:diz", "Kutuları diz"]],
		"yay": [["d:ok", "Ok at"], ["d:diz", "Kutuları diz"]],
		"kalkan": [["d:gelen", "Top gelsin"], ["d:sil", "Topları topla"]],
		"isik": [["d:yak", "Yak / söndür"], ["d:gece", "Gece / gündüz"]],
		"yanma": [["d:yak", "Yak / söndür"], ["d:gece", "Gece / gündüz"]],
		"ekran": [["d:yak", "Aç / kapat"], ["d:gece", "Gece / gündüz"]],
		"calgi": [["d:ezgi", "Ezgi çal"]],
		"ses": [["d:ezgi", "Müzik çal"], ["d:dur", "Durdur"]],
		"telefon": [["d:alarm", "Çaldır / aç"], ["d:tus", "Tuşlara bas"]],
		"saat": [["d:alarm", "Alarm"], ["d:tik", "Tik tak"]],
		"kap": [["d:dol", "Doldur"], ["d:bosalt", "Boşalt"]],
		"mobilya": [["d:birak", "Top bırak"], ["d:agir", "Kutu koy"], ["d:sil", "Topla"]],
		"giy": [["d:tak", "Tak / çıkar"], ["d:cevir", "Kendi dönsün"]],
		"ayak": [["d:adim", "Adım at"], ["d:yuru", "Yürüt / dur"]],
		"tekerli": [["d:zip", "Zıplat"]] if "kaykay" in str(a.bilgi.get("ad", "")).to_lower() else [["d:yuk", "Üstüne yük koy"], ["d:sil", "Yükü al"]],
		"bakma": [["d:bak", "İçinden bak"], ["d:cek", "Çek"]] if not _mercek() else [["d:bak", "İçinden bak"]],
		"puskur": [["d:sik", "Aç / kapat"]],
		"yemek": [["d:isir", "Isır"], ["d:yenile", "Yenile"]],
		"bitki": [["d:ruzgar", "Rüzgâr"], ["d:sula", "Sula"]],
		"gez": [["d:comel", "Eğil / kalk"], ["d:gece", "Gece / gündüz"]],
		"incele": [["d:kaldir", "Kaldır / bırak"], ["d:cevir", "Kendi dönsün"], ["d:gece", "Gece / gündüz"]],
	}
	match tip:
		"gez":
			a._ek("kol", "kol", "GEZ", Vector2(0, 1), Vector2(40, -330), Vector2(260, 260))
			a._ek("bak", "kol", "BAK", Vector2(1, 1), Vector2(-250, -280), Vector2(210, 210))
			y = -380.0
		"giy":
			a._ek("kol", "kol", "BAŞ", Vector2(0, 1), Vector2(40, -330), Vector2(260, 260))
		"kap":
			a._ek("kol", "kol", "TAŞI", Vector2(0, 1), Vector2(40, -330), Vector2(260, 260))
			a._ek("eg", "surgu", "EĞ", Vector2(1, 1), Vector2(-170, -430), Vector2(130, 370))
			y = -540.0
		"bakma":
			a._ek("kol", "kol", "ÇEVİR", Vector2(0, 1), Vector2(40, -330), Vector2(260, 260))
			a._ek("yakin", "surgu", "YAKINLAŞ", Vector2(1, 1), Vector2(-180, -430), Vector2(150, 370))
			y = -540.0
		"calgi":
			var n := ["Do", "Re", "Mi", "Fa", "Sol", "La"] if tini != "vurma" else ["Güm", "Tak", "Tom", "Trampet", "Zil", "Kasa"]
			for i in 6:
				a._ek("n:" + str(i), "bas", n[i], Vector2(0, 1), Vector2(28 + i * 112, -170), Vector2(104, 140))
			y = -290.0
		"yemek", "bitki", "dart", "basket":
			a._ek("kol", "kol", "ÇEVİR", Vector2(0, 1), Vector2(40, -330), Vector2(260, 260))
		"top":
			a._ek("kol", "kol", "YUVARLA", Vector2(0, 1), Vector2(40, -330), Vector2(260, 260))
		"savur", "kalkan", "yay":
			a._ek("kol", "kol", "YÜRÜ", Vector2(0, 1), Vector2(40, -330), Vector2(260, 260))
		"tekerli":
			a._ek("kol", "kol", "SÜR", Vector2(0, 1), Vector2(40, -330), Vector2(260, 260))
		_:
			a._ek("kol", "kol", "TAŞI", Vector2(0, 1), Vector2(40, -330), Vector2(260, 260))
	if tip == "top" and "bovling" in str(a.bilgi.get("ad", "")).to_lower():
		D["top"] = [["d:sut", "Yuvarla"], ["d:bas", "Lobutları diz"]]
	for d in D.get(tip, []):
		a._ek(d[0], "bas", d[1], Vector2(1, 1), Vector2(-256, y), Vector2(228, 88))
		y -= 100
	return y + 12

func _mercek() -> bool:
	var ad := str(a.bilgi.get("ad", "")).to_lower()
	return "dürbün" in ad or "mikroskop" in ad or "büyüteç" in ad or "teleskop" in ad

func bas_(t: String) -> void:
	if t.begins_with("n:"):
		var i := int(t.substr(2))
		_cal([262.0, 294.0, 330.0, 349.0, 392.0, 440.0][i] if tini != "vurma" else [90.0, 320.0, 150.0, 230.0, 700.0, 110.0][i], 1.0, "cirp" if tini == "vurma" and i == 4 else "")
		tut = 0.12
		return
	var ileri := Vector3(sin(a.yon), 0, cos(a.yon))
	match t.substr(2):
		"sut":
			var f: Vector3 = Vector3(-sin(a.kam_yaw), 0, -cos(a.kam_yaw))
			g.sleeping = false
			g.apply_central_impulse((f * 13 + Vector3.UP * (0.0 if kale.size() else 3.4)) * g.mass)
			_cal(150, 0.3, "vurma")
		"zip":
			if g is RigidBody3D:
				g.sleeping = false
				g.apply_central_impulse(Vector3.UP * 6 * g.mass)
			elif dik <= 0.0 and g.position.y < 0.05:
				dik = 4.6
		"bas":
			g.linear_velocity = Vector3.ZERO
			g.angular_velocity = Vector3.ZERO
			g.position = Vector3(0, a.yuk / 2 + 0.1, 0)
			if kale.size():
				_lobut()
		"zar":
			g.sleeping = false
			g.linear_velocity = Vector3(randf_range(-1, 1), 6, randf_range(-1, 1))
			g.angular_velocity = Vector3(randf_range(-14, 14), randf_range(-14, 14), randf_range(-14, 14))
		"at":
			var h: Vector3 = g.position + (Vector3(0, a.yuk * 0.86, a.boy * 0.1) if tip == "basket" else Vector3(randf_range(-0.2, 0.2) * a.eni, a.yuk * randf_range(0.35, 0.65), 0)).rotated(Vector3.UP, g.rotation.y)
			var on := Vector3(0, 0, 1).rotated(Vector3.UP, g.rotation.y)
			var b: Vector3 = h + on * (4.0 if tip == "basket" else 5.0)
			b.y = 1.4 if tip == "basket" else h.y
			var r := _bilye(0.06 * a.eni if tip == "basket" else 0.045, Color(0.86, 0.42, 0.14) if tip == "basket" else RENK[randi() % 4], b)
			var sn := 0.9 if tip == "basket" else 0.35
			r.linear_velocity = (h - b) / sn + Vector3.UP * 4.9 * sn
			if tip == "dart":
				r.gravity_scale = 1.0
				r.set_meta("sap", sn)
				r.get_child(0).queue_free()
				_ok_mesh(r, RENK[randi() % 4], max(a.eni, a.yuk) * 0.34)
				r.rotation.y = g.rotation.y
				r.lock_rotation = true
		"savur", "vur":
			if savur_t < 0:
				savur_t = 0.0
				savur_tip = 0 if t == "d:savur" else 1
				vurdu = false
				_cal(900, 0.35, "cirp", 0.4)
		"ok":
			var c := _kutu(Vector3(0.05, 0.05, 0.9), Color(0.45, 0.30, 0.17), g.position + ileri * (a.boy * 0.5 + 0.6) + Vector3.UP * 0.95, 0.25)
			c.rotation.y = a.yon
			c.linear_velocity = ileri * 19 + Vector3.UP * 1.6
			c.continuous_cd = true
			atilan.append(c)
			_cal(180, 0.4, "tel")
			tut = 0.15
		"diz":
			_hedef()
		"gelen":
			for i in 3:
				var q := _bilye(0.14, RENK[i], g.position + ileri * (6.0 + i * 1.2) + Vector3((i - 1) * 0.35, a.yuk * 0.55, 0))
				q.linear_velocity = -ileri * 9 + Vector3.UP * 2.2
		"yak":
			yanik = not yanik
			_cal(1800, 0.06, "cirp")
			if dokme:
				dokme.emitting = yanik
		"gece":
			gece = not gece
			_gece()
		"ezgi":
			sarki = [0, 2, 4, 2, 5, 4, 2, 0, 1, 3, 2, 1, 0, 4, 0]
			sarki_t = 0.0
		"dur":
			sarki = []
		"alarm":
			alarm = not alarm
			gec = 0.0
		"tus":
			sarki = [5, 3, 1, 4, 2, 5, 0]
			sarki_t = 0.0
		"tik":
			tik = not tik
			gec = 0.0
		"dol":
			doluyor = 2.2
		"bosalt":
			dolu = 0.0
		"birak":
			_bilye(0.13, RENK[randi() % 4], g.position + Vector3(randf_range(-0.2, 0.2) * a.eni, a.yuk + 0.9, randf_range(-0.15, 0.15) * a.boy))
		"agir":
			atilan.append(_kutu(Vector3.ONE * 0.3, RENK[randi() % 4], g.position + Vector3(randf_range(-0.12, 0.12) * a.eni, a.yuk + 0.6, 0), 4.0))
		"yuk":
			var yk: Vector3 = Vector3(0, 0.6, a.boy * 0.3 + 0.12) if a.yuk > a.boy * 1.6 else Vector3(0, a.yuk + 0.3, a.boy * 0.12)
			atilan.append(_kutu(Vector3.ONE * 0.28, RENK[randi() % 4], g.position + yk.rotated(Vector3.UP, g.rotation.y), 2.0))
			_ag_carpma()
		"sil":
			_temizle()
		"hamle":
			_hamle()
		"bastan":
			_satranc_diz()
		"tak":
			takili_h = 1.0 - takili_h
		"cevir":
			donuyor = not donuyor
		"kaldir":
			kaldir_h = 1.0 - kaldir_h
		"adim":
			if adim_t < 0:
				adim_t = 0.0
		"yuru":
			adim_ok = not adim_ok
			if adim_ok and adim_t < 0:
				adim_t = 0.0
		"bak":
			bakis = not bakis
			maske.visible = bakis
			a.kap.visible = not bakis
		"cek":
			kare.material.set_shader_parameter("k", 1.0)
			gec = 0.35
			_cal(2400, 0.12, "cirp")
		"sik":
			dokme.emitting = not dokme.emitting
			_cal(2600, 0.7, "cirp", 0.3)
		"isir":
			_isir()
		"yenile":
			isir.clear()
			_isir_yaz()
		"ruzgar":
			ruz_h = 0.0 if ruz_h > 0.5 else 1.0
		"sula":
			if akis == null:
				akis = _parca(Color(0.45, 0.72, 0.92, 0.85), 160, 0.9)
				akis.direction = Vector3.DOWN
				akis.spread = 20.0
				akis.position = Vector3(0, a.yuk * 1.25 + 0.3, 0)
				akis.one_shot = true
				g.add_child(akis)
			akis.restart()
			buyu_h = min(1.35, buyu_h + 0.07)
		"comel":
			say = 1 - say

func _isir_nokta() -> void:
	# yüzeyden seyrek örnek noktalar bir kez alınır; ısırık anında beklenmez
	var l := []
	_yuzler(a.kap, l)
	var ters: Transform3D = g.global_transform.affine_inverse()
	for m in l:
		var mi := m as MeshInstance3D
		var t: Transform3D = ters * mi.global_transform
		for i in mi.mesh.get_surface_count():
			var p: PackedVector3Array = mi.mesh.surface_get_arrays(i)[Mesh.ARRAY_VERTEX]
			for q in range(0, p.size(), maxi(1, p.size() / 1500)):
				isir_n.append(t * p[q])

func _isir_cevir(t: float) -> void:
	for i in isir.size():
		var w := Vector3(isir[i].x, isir[i].y, isir[i].z).rotated(Vector3.UP, t)
		isir[i] = Vector4(w.x, w.y, w.z, isir[i].w)
	_isir_yaz()

func _isir() -> void:
	# ekrandan bakılan yüzde yeni bir ısırık: kameradan nesneye ışın atıp yüzeye küre oyuk açar
	if isir.size() >= 8:
		isir.clear()
	var c: Vector3 = g.global_position + Vector3.UP * a.yuk * 0.5
	var bk: Vector3 = (c - a.kam.global_position).normalized()
	var sg: Vector3 = bk.cross(Vector3.UP).normalized()
	var ust: Vector3 = sg.cross(bk)
	var yer: Vector2 = [Vector2(0.55, 0.35), Vector2(-0.6, 0.3), Vector2(0.45, 0.62), Vector2(-0.35, 0.66), Vector2(0.1, 0.3), Vector2(0.8, -0.1), Vector2(-0.8, -0.1), Vector2(0, 0.7)][isir.size()]
	var en: float = max(a.eni, a.boy) * 0.5
	var he: Vector3 = c + sg * yer.x * en + ust * yer.y * max(a.yuk * 0.5, en * 0.35)
	var iyi := 1e9
	var no := he
	var td: Transform3D = g.global_transform
	for v in isir_n:
		var w: Vector3 = td * v
		var f: Vector3 = w - he
		var dr: float = f.dot(bk)
		var d: float = (f - bk * dr).length() * 1.6 + dr      # ışına yakın noktaların kameraya en yakını
		if d < iyi:
			iyi = d
			no = w
	isir.append(Vector4(no.x, no.y, no.z, max(en * 0.34, a.yuk * 0.16)))
	_isir_yaz()
	tut = 0.3
	_cal(1500, 0.25, "cirp")

# ---- her kare ----
func adim(dt: float) -> void:
	var v: Vector2 = a._tus()
	var ileri := Vector3(-sin(a.kam_yaw), 0, -cos(a.kam_yaw))
	var sag := Vector3(cos(a.kam_yaw), 0, -sin(a.kam_yaw))
	var ist := sag * v.x - ileri * v.y
	var hz: float = max(a.boy, a.yuk) * 0.6 + 0.9
	match tip:
		"top", "zar":
			if v.length() > 0.08 and tip == "top":
				g.sleeping = false
				g.apply_central_force(ist * g.mass * 11.0)
		"gez":
			goz += ist * dt * 2.6
			# nesnenin içine girilmez
			var ic := Vector3(goz.x / (a.eni * 0.5 + 0.9), 0, goz.z / (a.boy * 0.5 + 0.9))
			if abs(ic.x) < 1.0 and abs(ic.z) < 1.0:
				if abs(ic.x) > abs(ic.z):
					goz.x = sign(ic.x) * (a.eni * 0.5 + 0.9)
				else:
					goz.z = (sign(ic.z) if ic.z != 0 else 1.0) * (a.boy * 0.5 + 0.9)
			goz = goz.limit_length(60.0)
		"giy":
			bas.rotation.y = lerp_angle(bas.rotation.y, v.x * 1.1 + (bas.rotation.y + dt * 0.9 if donuyor else 0.0), 1.0 if donuyor else dt * 6.0)
			bas.rotation.x = lerp(bas.rotation.x, v.y * 0.45, dt * 6.0)
			takili = move_toward(takili, takili_h, dt * 1.8)
			g.position = goz + Vector3(0, a.yuk * 0.9 + 0.35, 0.25) * (1.0 - smoothstep(0.0, 1.0, takili))
		"yemek", "bitki", "dart", "basket":
			g.rotation.y += v.x * dt * 2.2
			if tip == "yemek":
				if v.length() > 0.1 and isir.size():     # ısırıklar nesneyle döner
					_isir_cevir(v.x * dt * 2.2)
			elif tip == "bitki":
				ruzgar = lerp(ruzgar, ruz_h, dt * 1.6)
				buyu = lerp(buyu, buyu_h, dt * 1.2)
				g.scale = Vector3.ONE * buyu
				for m in sm:
					m.set_shader_parameter("ru", ruzgar)
			for r in atilan:
				if is_instance_valid(r) and r.has_meta("sap"):
					var s: float = float(r.get_meta("sap")) - dt
					r.set_meta("sap", s)
					if s <= 0.0:
						r.freeze = true
						var yz: Vector3 = Vector3(0, 0, 1).rotated(Vector3.UP, g.rotation.y)
						r.global_position += yz * (a.boy * 0.5 - (r.global_position - g.global_position).dot(yz))      # ucu tahtanın yüzünde
						r.reparent(g)
						r.remove_meta("sap")
						_cal(500, 0.12, "vurma")
		"savur", "yay", "kalkan", "tekerli":
			if v.length() > 0.08:
				a.yon = rotate_toward(a.yon, atan2(ist.x, ist.z), dt * (3.2 if tip == "tekerli" else 4.5))
			a.hiz = move_toward(a.hiz, v.length() * (3.6 if tip == "tekerli" else 2.4), dt * 5.0)
			g.position += Vector3(sin(a.yon), 0, cos(a.yon)) * a.hiz * dt
			g.rotation.y = a.yon
			if v.length() > 0.08 and a.dokun.is_empty():
				a.kam_yaw += clamp(wrapf(a.yon + PI - a.kam_yaw, -PI, PI), -1.0, 1.0) * dt * 0.9 * clamp(-v.y + abs(v.x) * 0.6, 0.0, 1.0)
			if tip == "savur":
				_savur(dt)
			if tip == "tekerli" and (dik > 0.0 or g.position.y > 0.0):
				dik -= 9.8 * dt
				g.position.y = max(0.0, g.position.y + dik * dt)
				g.rotation.x = -clamp(dik * 0.09, -0.35, 0.35) if g.position.y > 0.0 else 0.0
				if g.position.y <= 0.0:
					dik = 0.0
		"bakma":
			a.kam_yaw -= v.x * dt * (0.7 if bakis else 1.6)
			a.kam_pit = clamp(a.kam_pit + v.y * dt * 0.8, -0.1, 1.35)
			if not bakis:
				g.rotation.y = a.kam_yaw + PI
		_:
			g.position += ist * hz * dt
			g.position = g.position.limit_length(45.0) if g.position.y == 0 else g.position
	if tip == "ayak":
		_ayak(dt)
	if tip == "satranc":
		if donuyor:
			g.rotation.y += dt * 0.5
		_satranc(dt)
	if tip == "incele":
		kaldir = move_toward(kaldir, kaldir_h, dt * 1.6)
		var k := smoothstep(0.0, 1.0, kaldir)
		a.kap.position = Vector3(0, a.yuk * 0.5 + k * (a.yuk * 0.6 + 0.5), 0) + a.kap.basis * Vector3(0, -a.yuk * 0.5, 0)
		a.kap.rotation.x = k * (0.32 + sin(Time.get_ticks_msec() * 0.0009) * 0.30)
		if donuyor:
			g.rotation.y += dt * 0.8
	_kap(dt)
	for i in isiklar.size():
		var tm := Time.get_ticks_msec() * 0.001
		var tt := 1.0
		if tip == "yanma":
			tt = 0.8 + 0.2 * sin(tm * 11.0) * sin(tm * 7.3)
		elif tip == "ekran":
			tt = 0.75 + 0.25 * sin(tm * 3.1 + sin(tm * 9.0))
			isiklar[i].light_color = Color.from_hsv(fposmod(tm * 0.07, 1.0), 0.35, 1.0)
		isiklar[i].light_energy = lerp(isiklar[i].light_energy, (2.6 if gece else 1.2) * tt if yanik else 0.0, dt * 14.0)
	if sarki.size():
		sarki_t -= dt
		if sarki_t <= 0:
			var i: int = sarki.pop_front()
			_cal([262.0, 294.0, 330.0, 349.0, 392.0, 440.0][i] * (2.4 if tip == "telefon" else 1.0), 0.18 if tip == "telefon" else 0.6, "tus" if tip == "telefon" or tip == "ses" else "")
			sarki_t = 0.34
			tut = 0.12
			if sarki.is_empty() and tip == "ses":
				sarki = [0, 2, 4, 2, 5, 4, 2, 0, 1, 3, 2, 1, 0, 4, 0]
	if alarm or tik:
		gec -= dt
		if gec <= 0:
			if alarm:
				_cal(1250 if tip == "telefon" else 1600, 0.8, "zil")
				_halka()
				tut = 0.85
				gec = 0.85
			else:
				say = 1 - say
				_cal(2600 if say else 2000, 0.05, "cirp")
				gec = 0.5
	if kare and gec > 0:
		gec -= dt
		kare.material.set_shader_parameter("k", clamp(gec / 0.35, 0.0, 1.0))
	if tut > 0:
		tut -= dt
		var gz := 0.022
		if alarm:       # çalar saat ve telefon çalarken gözle görülür titrer, hafifçe zıplar
			gz = 0.075
			a.kap.position.y = abs(sin(tut * 38.0)) * a.yuk * 0.035 if tut > 0 else 0.0
			a.kap.rotation.z = sin(tut * 55.0) * gz if tut > 0 else 0.0
		else:
			a.kap.rotation.z = sin(tut * 90.0) * gz if tut > 0 else 0.0

func _savur(dt: float) -> void:
	var dur := Vector3(-0.3, 0, -0.18)
	if savur_t < 0:
		pv.rotation = pv.rotation.lerp(dur, dt * 9.0)
		return
	savur_t += dt / 0.62
	var s := savur_t
	var p: float = -smoothstep(0.0, 0.34, s) + 2.0 * smoothstep(0.36, 0.66, s) if s < 0.8 else 1.0
	if savur_tip == 0:
		pv.rotation = Vector3(1.25 * smoothstep(0.1, 0.4, s), 0, 0)
		pv.rotation.y = -p * 1.35
	else:
		pv.rotation = Vector3(p * 1.1 + 0.15, 0, 0)
	if s > 0.5 and not vurdu:
		vurdu = true
		var uz: float = max(a.yuk, max(a.boy, a.eni))
		var on := Vector3(sin(a.yon), 0, cos(a.yon))
		var yn := Vector3(cos(a.yon), 0, -sin(a.yon))
		var n := 0
		for c in a.get_children():
			if c is RigidBody3D:
				var f: Vector3 = c.global_position - g.global_position
				f.y = 0
				if f.length() < uz + 0.75 and f.normalized().dot(on) > 0.25:
					c.sleeping = false
					c.apply_impulse((on * 3.0 - yn * 3.4 if savur_tip == 0 else on * 3.6 + Vector3.UP * 1.0) * c.mass, Vector3(0, 0.12, 0))
					n += 1
		if n:
			_cal(130, 0.3, "vurma")
	if s >= 1.0:
		savur_t = -1.0

func _ayak(dt: float) -> void:
	if adim_t < 0:
		return
	adim_t += dt / 0.55
	var s: float = min(adim_t, 1.0)
	g.position += Vector3(sin(g.rotation.y), 0, cos(g.rotation.y)) * dt * a.boy * 1.3 * sin(PI * s)
	a.kap.position.y = sin(PI * s) * a.yuk * 0.4
	a.kap.rotation.x = sin(TAU * s) * 0.4
	if adim_t >= 1.0:
		_cal(120, 0.2, "vurma", 0.5)
		adim_t = 0.0 if adim_ok else -1.0
		if g.position.length() > 9.0:
			g.rotation.y += PI * 0.5

func _kap(dt: float) -> void:
	if tip != "kap":
		return
	var e: float = a._d("eg") * 1.9
	var rz: float = lerp(a.kap.rotation.x, e, dt * 8.0)
	a.kap.rotation.x = rz
	# devrilirken tabanının ön kenarı yerde kalsın, sonra hafifçe kalksın
	a.kap.position = Vector3(0, sin(min(rz, 1.57)) * (a.boy * 0.5 + a.yuk * 0.35), 0)
	doluyor -= dt
	akis.emitting = doluyor > 0 and rz < 0.4
	if akis.emitting:
		dolu = min(1.0, dolu + dt * 0.5)
	var es: float = lerp(1.35, 0.55, dolu)      # doluyken az eğmek yeter
	var ak := dolu > 0.0 and rz > es
	dokme.emitting = ak
	if ak:
		dolu = max(0.0, dolu - min(dt, 0.1) * (0.20 + (rz - es) * 0.22))
		var ag: Vector3 = a.kap.global_transform * Vector3(0, a.yuk * 0.93, a.boy * 0.42)
		dokme.global_position = ag
		dokme.direction = Vector3(0, 0, 1)
	a.gosterge.text = "%" + str(int(round(dolu * 100))) + " dolu"

# kamera bu bölümün elindeyse true döner
func kamera(_dt: float) -> bool:
	if tip == "gez" and a.kam_mod == 0:
		var h: float = 0.8 if say else 1.65
		a.kam_pit = clamp(a.kam_pit, -0.9, 0.9)
		a.kam.global_position = goz + Vector3.UP * h
		a.kam.look_at(a.kam.global_position + Vector3(-sin(a.kam_yaw) * cos(a.kam_pit), -sin(a.kam_pit), -cos(a.kam_yaw) * cos(a.kam_pit)), Vector3.UP)
		a.kam.v_offset = 0.0
		return true
	if tip == "bakma" and bakis:
		a.kam.fov = lerp(48.0, 5.0, pow(a._d("yakin"), 0.6))
		a.kam.global_position = g.position + Vector3.UP * max(1.0, a.yuk * 0.6)
		a.kam.look_at(a.kam.global_position + Vector3(-sin(a.kam_yaw), 0.25 - a.kam_pit * 0.8, -cos(a.kam_yaw)), Vector3.UP)
		a.kam.v_offset = 0.0
		maske.material.set_shader_parameter("en", a.ui.size.x / a.ui.size.y)
		return true
	a.kam.fov = 55
	return false

# ---- satranç: taşlar ayrı parçadır, her basışta sıradaki hamle oynanır ----
const HAMLE := ["e2e4", "e7e5", "f1c4", "b8c6", "d1h5", "g8f6", "h5f7"]
var kare_b := 0.0
var sah_yon := 1.0
var taslar := {}             # kare adı -> taş
var ilk := []                # [taş, kare, ilk yeri]
var oynayan := []            # [taş, nereden, nereye, geçen süre, yükseklik]
var ham := 0
func _yer(k: String) -> Vector3:
	return Vector3(sah_yon * (k.unicode_at(0) - 97 - 3.5) * kare_b, 0, (k.unicode_at(1) - 49 - 3.5) * kare_b)

func _satranc_kur() -> void:
	var l := []
	_yuzler(a.kap, l)
	if l.size() < 33:
		tip = "incele"
		return
	kare_b = a.eni * 0.1047
	a.kam_uz = a.eni * 2.7 + 0.8
	a.kam_pit = 0.72
	a.kam_yaw = PI - 0.35
	var tepe := 0.0
	var t := []
	for m in l:
		var b: AABB = (m as MeshInstance3D).get_aabb()
		var d: Transform3D = g.global_transform.affine_inverse() * (m as MeshInstance3D).global_transform if (m as Node).is_inside_tree() else _yerel(m)
		b = d * b
		if b.size.x > a.eni * 0.5:
			continue
		var c := b.get_center()
		t.append([m, c, d])
		if c.z < 0 and b.end.y > tepe:      # beyaz şah: en uzun taş
			tepe = b.end.y
			sah_yon = sign(c.x)
	for q in t:
		var c: Vector3 = q[1]
		var k := char(97 + clampi(roundi(sah_yon * c.x / kare_b + 3.5), 0, 7)) + char(49 + clampi(roundi(c.z / kare_b + 3.5), 0, 7))
		# taş, kendi karesinin ortasından oynasın diye bir düğüme bağlanır
		var n := Node3D.new()
		g.add_child(n)
		n.position = Vector3(c.x, 0, c.z)
		(q[0] as Node).get_parent().remove_child(q[0])
		n.add_child(q[0])
		(q[0] as MeshInstance3D).transform = Transform3D(Basis.IDENTITY, -n.position) * (q[2] as Transform3D)
		ilk.append([n, k, n.position])
	_satranc_diz()

func _yerel(m: Node3D) -> Transform3D:
	var d := m.transform
	var u := m.get_parent()
	while u and u != g:
		d = (u as Node3D).transform * d
		u = u.get_parent()
	return d

func _satranc_diz() -> void:
	oynayan.clear()
	taslar.clear()
	ham = 0
	for q in ilk:
		(q[0] as Node3D).position = q[2]
		(q[0] as Node3D).rotation = Vector3.ZERO
		taslar[q[1]] = q[0]

func _hamle() -> void:
	if oynayan.size():
		return
	if ham >= HAMLE.size():
		_satranc_diz()
		return
	var h: String = HAMLE[ham]
	var n := h.substr(0, 2)
	var v := h.substr(2, 2)
	if not taslar.has(n):
		return
	if taslar.has(v):            # alınan taş tahtanın kenarına konur
		oynayan.append([taslar[v], taslar[v].position, Vector3(-sah_yon * kare_b * 4.35, 0, kare_b * 2.5), -0.35, 1.6])
	oynayan.append([taslar[n], taslar[n].position, _yer(v), 0.0, 1.9 if absi(n.unicode_at(0) - v.unicode_at(0)) == 1 and n.unicode_at(1) in [49, 56] else 0.9])
	taslar[v] = taslar[n]
	taslar.erase(n)
	ham += 1

func _satranc(dt: float) -> void:
	for q in oynayan.duplicate():
		q[3] += dt / 0.7
		var s := smoothstep(0.0, 1.0, float(q[3]))
		(q[0] as Node3D).position = (q[1] as Vector3).lerp(q[2], s) + Vector3.UP * sin(s * PI) * kare_b * float(q[4])
		if q[3] >= 1.0:
			oynayan.erase(q)
			_cal(420, 0.1, "vurma")
	if ham >= HAMLE.size() and oynayan.is_empty() and taslar.has("e8"):      # mat: siyah şah devrilir
		var k: Node3D = taslar["e8"]
		k.rotation.x = move_toward(k.rotation.x, -PI / 2, dt * 2.4)
		k.position.y = a.yuk * 0.24 * smoothstep(0.0, 1.0, -k.rotation.x / (PI / 2))
