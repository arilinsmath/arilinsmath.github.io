# -*- coding: utf-8 -*-
# Un juego por tema: (tipo, intro, items). Tipos: rel (parejas), ord (ordenar pasos), ws (sopa con enunciados), cw (crucigrama).
G2={}
from juegos2_a import A
from juegos2_b import B
from juegos2_c import C
from juegos2_d import D
G2.update(A);G2.update(B);G2.update(C)
G2['tfme']=dict(G2.get('tfme',{}),**D['tfme'])
from juegos2_iime import D as _DI
G2['iime']=dict(G2.get('iime',{}),**_DI['iime'])
from juegos2_aing import D as _DA
G2['aing']=dict(G2.get('aing',{}),**_DA['aing'])
