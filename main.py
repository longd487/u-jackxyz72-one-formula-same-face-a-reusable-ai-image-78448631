import os

TEXT = """SAME-FACE:paste FACE+STYLE+LIGHT verbatim;edit [slots] only.
FACE Mara,34:long oval,high cheekbones,narrow jaw;deep-set wide almond hazel eyes(one eye-width apart),straight low brows;narrow upturned nose;full lower/thin upper lip,left dimple;olive skin,pores,freckles,mole under left eye;black centre-part hair,widow's peak.Never rounder/plastic.
STYLE+LIGHT:35mm film,grain,teal-amber,soft contrast;key=softbox left 45° 5600K;rim=warm back-right;catchlight 10 o'clock;bg darker.
TEMPLATE:"[FACE],[STYLE+LIGHT],[pose=standing,gaze at lens],[wardrobe=coat],[scene=studio],[camera=85mm f/2.8],photorealistic."
3 SCENES,same lock:1 Studio=template.2 Rain:walking,umbrella,red coat,neon dusk,50mm.3 Kitchen:seated laughing,mug,cream sweater,sunlit,35mm.Keep mole,peak,wide eyes,left key,warm rim.
CHECK fail=re-render:mole+peak?eye spacing/catchlight?brows/dimple?key left/rim right?palette+grain,real skin?hands?
REUSE:swap FACE,6+ anchors(shape,eyes,brow,nose,mouth,mark,hairline);STYLE+LIGHT fixed."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT))
