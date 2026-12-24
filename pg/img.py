# -*- coding: utf-8 -*-
import os
D = '/workspace/naqaa-site/assets/photos/x'
BUCKETS = {
 'cleaner': ['209271.jpg','6195103.jpg','6195111.jpg','6195198.jpg','6195275.jpg','6195950.jpg','6197053.jpg','6224257.jpg','7484836.jpg','7492984.jpg','8055202.jpg','9462167.jpg','9462233.jpg','5591852.jpg','5591924.jpg','6004124.jpg','15073429.jpg','27176672.jpg','9462309.jpg'],
 'sofa': ['27176673.jpg','4401537.jpg','30238384.jpg','9462133.jpg','9462144.jpg','4107278.jpg'],
 'pool': ['5928875.jpg','7061667.jpg','10991430.jpg','12431670.jpg','19075385.jpg','28843944.jpg','32248269.jpg','28243011.jpg','30546817.jpg'],
 'glass': ['5100851.jpg','8811390.jpg','31435403.jpg','34023076.jpg','39772103.jpg','37440103.jpg'],
 'office': ['6197111.jpg','6197121.jpg','34516670.jpg','38767972.jpg','41316104.jpg','40611429.jpg'],
 'interior': ['18615521.jpg','19351555.jpg','28584436.jpg','31495415.jpg','32891108.jpg','33796853.jpg','34108113.jpg','35868028.jpg','38355761.jpg','39420375.jpg','4792771.jpg'],
 'kitchen': ['5893075.jpg','7640977.jpg','7641231.jpg','7641392.jpg','9462196.jpg','10573233.jpg','10573234.jpg','16782669.jpg','16782673.jpg','8774365.jpg','8774511.jpg'],
 'laundry': ['282892.jpg','3770141.jpg','4210378.jpg','4794851.jpg','5424920.jpg','6466227.jpg','6466228.jpg','6466482.jpg','6466495.jpg','11733651.jpg','16652834.jpg'],
 'villa': ['30409999.jpg','34190616.jpg','34243923.jpg','35397759.jpg','35397761.jpg','35707773.jpg','36355688.jpg','37618622.jpg','39630367.jpg','39016621.jpg','12741260.jpg','11661020.jpg','29887340.jpg','40808285.jpg','17174767.jpg','13752348.jpg','34188582.jpg','39011061.jpg','41389845.jpg','35361412.jpg','7587880.jpg','8134821.jpg','28054848.jpg'],
}
ALL = [f for v in BUCKETS.values() for f in v]
missing = [f for f in ALL if not os.path.exists(os.path.join(D, f))]
print('buckets', {k: len(v) for k, v in BUCKETS.items()}, 'total', len(ALL), 'missing', missing)
