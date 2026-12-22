extends Node3D
# Sürükle: döndür. İki parmak ya da tekerlek: yakınlaştır. Düğmeler: animasyonlar.
const TEK := __TEK__
var merkez := Vector3.ZERO
var uzak := 4.0
var yatay := 0.6
var dikey := 0.25
var parmak := {}

func _ready() -> void:
	var kutu := AABB()
	var ilk := true
	for m in $Model.find_children("*", "MeshInstance3D", true, false):
		var b: AABB = m.global_transform * m.get_aabb()
		kutu = b if ilk else kutu.merge(b)
		ilk = false
	merkez = kutu.get_center()
	uzak = maxf(0.05, kutu.size.length() * 1.5)
	$Kamera.near = uzak * 0.01
	$Kamera.far = uzak * 50.0
	var oynat := $Model.find_children("*", "AnimationPlayer", true, false)
	if not oynat.is_empty():
		var o: AnimationPlayer = oynat[0]
		for ad in o.get_animation_list():
			if not (String(ad) in TEK):
				o.get_animation(ad).loop_mode = Animation.LOOP_LINEAR
			var d := Button.new()
			d.text = String(ad)
			d.custom_minimum_size = Vector2(120, 64)
			d.pressed.connect(func(): o.play(ad))
			$Hareketler.add_child(d)
	_kamera()

func _kamera() -> void:
	var y := Vector3(sin(yatay) * cos(dikey), sin(dikey), cos(yatay) * cos(dikey))
	$Kamera.look_at_from_position(merkez + y * uzak, merkez)

func _unhandled_input(o: InputEvent) -> void:
	if o is InputEventScreenTouch:
		if o.pressed:
			parmak[o.index] = o.position
		else:
			parmak.erase(o.index)
	elif o is InputEventScreenDrag and parmak.size() == 2:
		var k: Array = parmak.keys()
		var once: float = parmak[k[0]].distance_to(parmak[k[1]])
		parmak[o.index] = o.position
		uzak *= once / maxf(1.0, parmak[k[0]].distance_to(parmak[k[1]]))
	elif o is InputEventScreenDrag or (o is InputEventMouseMotion and o.button_mask & 1 and parmak.is_empty()):
		yatay -= o.relative.x * 0.008
		dikey = clampf(dikey + o.relative.y * 0.008, -1.4, 1.4)
	elif o is InputEventMouseButton and o.button_index == MOUSE_BUTTON_WHEEL_UP:
		uzak *= 0.92
	elif o is InputEventMouseButton and o.button_index == MOUSE_BUTTON_WHEEL_DOWN:
		uzak *= 1.08
	else:
		return
	_kamera()
