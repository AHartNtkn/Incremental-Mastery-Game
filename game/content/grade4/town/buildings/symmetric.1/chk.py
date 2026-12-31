import sys
sys.path.insert(0, '/home/user/Incremental-Mastery-Game/game/tools/art')
import draw, numpy as np
folder, ups, w = draw.load('grade4', 'symmetric.1')
art = draw.pieces(folder, 'symmetric.1', ups, w)
for u in ups:
    def own(n):
        def scene(*names):
            k = draw.kit('symmetric.1')
            for m in names:
                k.tag = m; k.at(0, 0); draw.runpy.run_path(str(folder / f"{m}.py"))["draw"](k)
            return draw.layers(k.solids)[0]
        return scene('building', n).tag == n
    m = own(u['id'])
    print(u['id'], int(m.sum()), "asymmetric pixels:", int((m ^ m[:, ::-1]).sum()))
