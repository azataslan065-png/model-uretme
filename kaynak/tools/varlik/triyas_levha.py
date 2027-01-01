import requests,io,json
from PIL import Image,ImageDraw
H={'User-Agent':'model-uretme/1.0 (github.com/azataslan065-png/model-uretme)'};O='/tmp/v'
D='brown_mud_03 brown_mud brown_mud_dry brown_mud_leaves_01 mud_forest forest_floor forest_ground_04 forest_ground_05 forest_ground_06 forrest_ground_03 forrest_sand_01 dry_decay_leaves aerial_wood_snips roots red_mud_stones red_dirt_mud_01 red_laterite_soil_stones cracked_red_ground terrain_red_01 mud_cracked_dry_03 mud_cracked_dry_riverbed_002 dry_mud_field_001 dry_ground_01 dry_ground_rocks dry_riverbed_rock dirt_floor coral_mud_01 aerial_mud_1 dirt_aerial_02 dirt_aerial_03 aerial_sand gravelly_sand sandy_gravel_02 damp_beach_sand pebble_ground_01 dry_river_pebbles clean_pebbles burned_ground_01 dark_rock dark_rock_02 rocks_ground_05 rocks_ground_06 rocky_terrain_02 rock_pitted_mossy worn_rock_natural_01 sandstone_cracks rock_face rock_boulder_dry rock_surface tiger_rock marble_cliff_01 quarry_wall pine_bark knotted_pine_bark palm_bark palm_tree_bark metasequoia_bark japanese_cedar_bark chinese_cedar_bark bark_brown_02 aerial_rocks_02 rock_08'.split()
G='kloofendal_misty_morning_puresky kloofendal_overcast_puresky kloofendal_48d_partly_cloudy_puresky kloofendal_28d_misty_puresky kloppenheim_06_puresky kloppenheim_02_puresky kloppenheim_07_puresky qwantani_afternoon_puresky qwantani_late_afternoon_puresky wasteland_clouds_puresky qwantani_dusk_2_puresky table_mountain_2_puresky mud_road_puresky drakensberg_solitary_mountain_puresky overcast_soil_puresky evening_road_01_puresky lonely_road_afternoon_puresky qwantani_sunset_puresky rosendal_park_sunset_puresky industrial_sunset_02_puresky aristea_wreck_puresky belfast_sunset_puresky'.split()
M='fern_02 moss_01 root_cluster_01 root_cluster_02 single_root pine_roots tree_stump_01 tree_stump_02 dead_tree_trunk dead_tree_trunk_02 bark_debris_01 dry_branches_medium_01 dead_quiver_trunk dead_quiver_branch_01 namaqualand_boulder_02 namaqualand_boulder_03 namaqualand_boulder_05 namaqualand_boulders_01 namaqualand_rocks_01 namaqualand_cliff_02 coastal_cliff_01 rock_07 rock_09 stone_01 sand_rocks_small_01 moon_rock_01 moon_rock_03 island_tree_01 island_tree_02 island_tree_03 searsia_lucida shrub_02 pine_tree_01 fir_tree_01 pine_sapling_medium pachira_aquatica_01 rock_moss_set_01'.split()
ACG='Lava001 Lava002 Lava003 Lava004 Lava005 Moss001 Moss002 Moss003 Moss004 Ground037 Ground048 Ground054 Ground067 Ground068 Ground080 Ground103 Rock035 Rock051 Rock058 Gravel040'.split()
def sh(L,f,ad,w=256,h=256,c=8):
    r=-(-len(L)//c);S=Image.new('RGB',(c*w,r*(h+16)),'white');d=ImageDraw.Draw(S)
    for i,a in enumerate(L):
        try: m=Image.open(io.BytesIO(requests.get(f(a),headers=H,timeout=60).content)).convert('RGBA');b=Image.new('RGBA',m.size,'white');b.alpha_composite(m);m=b.convert('RGB').resize((w,h));S.paste(m,(i%c*w,i//c*(h+16)+16))
        except Exception as e: print('HATA',a,e)
        d.text((i%c*w+2,i//c*(h+16)+2),a,fill='black')
    S.save(O+'/'+ad,quality=82)
cd=lambda a:f'https://cdn.polyhaven.com/asset_img/thumbs/{a}.png?width=256&height=256'
sh(D,cd,'doku.jpg');sh(M,cd,'model.jpg');sh(G,lambda a:f'https://cdn.polyhaven.com/asset_img/primary/{a}.png?width=512&height=256','gok.jpg',512,256,4)
B={x['assetId']:x['previewImage']['256-PNG'] for x in requests.get('https://ambientcg.com/api/v2/full_json',params={'id':','.join(ACG),'include':'imageData','limit':100},headers=H,timeout=90).json()['foundAssets']}
sh(ACG,lambda a:B[a],'acg.jpg')
