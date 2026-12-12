"""Apply the eight Java 21 / Minecraft 1.21.1 compilation fixes to DEV84."""
from pathlib import Path
import sys

root = Path(sys.argv[1]) / "src/main/java/fr/industriespatiale/game"
fixes = [
    ("NodeEntity.java", "Locale.FR", "Locale.FRANCE", 4),
    ("StationPressureEvents.java", "new AABB(b,b.offset(1,1,1))", "new AABB(net.minecraft.world.phys.Vec3.atLowerCornerOf(b),net.minecraft.world.phys.Vec3.atLowerCornerOf(b.offset(1,1,1)))", 1),
    ("LunarStationEvents.java", "new AABB(base.offset(-s.halfX,-12,-s.halfZ),base.offset(s.halfX+1,5,s.halfZ+1))", "new AABB(net.minecraft.world.phys.Vec3.atLowerCornerOf(base.offset(-s.halfX,-12,-s.halfZ)),net.minecraft.world.phys.Vec3.atLowerCornerOf(base.offset(s.halfX+1,5,s.halfZ+1)))", 1),
    ("MarsOutpostEvents.java", "new AABB(b.offset(-MarsOutpost.HALF_X,0,-MarsOutpost.HALF_Z),b.offset(MarsOutpost.HALF_X+1,MarsOutpost.HEIGHT+1,MarsOutpost.HALF_Z+1))", "new AABB(net.minecraft.world.phys.Vec3.atLowerCornerOf(b.offset(-MarsOutpost.HALF_X,0,-MarsOutpost.HALF_Z)),net.minecraft.world.phys.Vec3.atLowerCornerOf(b.offset(MarsOutpost.HALF_X+1,MarsOutpost.HEIGHT+1,MarsOutpost.HALF_Z+1)))", 1),
    ("EuropaOutpostEvents.java", "new AABB(b.offset(-EuropaOutpost.HALF_X,0,-EuropaOutpost.HALF_Z),b.offset(EuropaOutpost.HALF_X+1,EuropaOutpost.HEIGHT+1,EuropaOutpost.HALF_Z+1))", "new AABB(net.minecraft.world.phys.Vec3.atLowerCornerOf(b.offset(-EuropaOutpost.HALF_X,0,-EuropaOutpost.HALF_Z)),net.minecraft.world.phys.Vec3.atLowerCornerOf(b.offset(EuropaOutpost.HALF_X+1,EuropaOutpost.HEIGHT+1,EuropaOutpost.HALF_Z+1)))", 1),
]
for name, old, new, expected in fixes:
    path = root / name
    source = path.read_text(encoding="utf-8")
    count = source.count(old)
    if count != expected:
        raise RuntimeError(f"{name}: expected {expected} matches, found {count}")
    path.write_text(source.replace(old, new), encoding="utf-8")
    print(f"{name}: {count} corrections")
