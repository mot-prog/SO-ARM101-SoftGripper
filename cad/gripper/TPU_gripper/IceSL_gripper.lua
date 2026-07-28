-- 1. Chargement des modèles 3D
imp_asset0 = load_centered_on_plate('C:\\Users\\rapho\\OneDrive\\Documents\\.POLYTECH_3EME_ANNEE\\3A_2\\Stage\\SO-ARM100-SoftGripper\\STL\\TPU_gripper\\IceSL_gripper.stl')
imp_asset2 = load_centered_on_plate('C:\\Users\\rapho\\OneDrive\\Documents\\.POLYTECH_3EME_ANNEE\\3A_2\\Stage\\SO-ARM100-SoftGripper\\STL\\TPU_gripper\\IceSL_brush.stl')

-- 2. Création et positionnement des objets
gripper = translate(0,0,0) * rotate(0,0,0) * scale(1) * imp_asset0
boite_outil = translate(9.5,-22,0) * rotate(0,0,0) * scale(1) * imp_asset2

-- 3. Opérations Booléennes pour séparer les deux zones
partie_souple = difference(gripper, boite_outil)
partie_rigide = intersection(gripper, boite_outil)

-- 4. Émission avec assignation des numéros de Brush
emit(partie_souple, 0) -- Brush 0
emit(partie_rigide, 1) -- Brush 1

-- 5. PARAMÈTRES : Zone Intérieure (Souple) - Brush 0
set_setting_value('infill_percentage_0', 15)
-- Suppression totale des planchers/plafonds pour le Brush 0
set_setting_value('cover_thickness_mm_0', 0)
set_setting_value('cover_thickness_top_mm_0', 0)
set_setting_value('cover_thickness_bottom_mm_0', 0)

-- 6. PARAMÈTRES : Zone Extérieure (Rigide) - Brush 1
set_setting_value('infill_percentage_1', 80)
set_setting_value('infill_type_1', 'polyfoam') 
-- Suppression totale des planchers/plafonds pour le Brush 1
set_setting_value('cover_thickness_mm_1', 0)
set_setting_value('cover_thickness_top_mm_1', 0)
set_setting_value('cover_thickness_bottom_mm_1', 0)