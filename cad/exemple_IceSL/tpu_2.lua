
imp_asset0 = load('C:\\Users\\thor\\Documents\\Projets_Maxence\\FoamBot\\00_Final_FoamBOT\\stl\\tpu23.STL')
emit(translate(-0.4,-0.6,0) * rotate(270,0,0) * scale(1) * imp_asset0,1)

imp_asset1 = load('C:\\Users\\thor\\Documents\\Projets_Maxence\\FoamBot\\00_Final_FoamBOT\\stl\\tpu21.STL')
emit(translate(2.6,2.6,5.27) * rotate(270,0,0) * scale(1) * imp_asset1,1)

imp_asset2 = load('C:\\Users\\thor\\Documents\\Projets_Maxence\\FoamBot\\00_Final_FoamBOT\\stl\\tpu22.STL')
emit(translate(0,0,-4.69) * rotate(270,0,0) * scale(1) * imp_asset2,0)
