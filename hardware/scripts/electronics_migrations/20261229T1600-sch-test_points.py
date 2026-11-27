"""Add 15 test point symbols (TP1 to TP15) to the schematic.

What it does (text edits only):
1. Adds the symbol Connector:TestPoint to the symbol list of three sheets.
2. Adds a "Test points" block to each sheet: 11 points on power.kicad_sch,
   2 on controller.kicad_sch, 2 on led_matrix.kicad_sch.
   Each point has footprint TestPoint:TestPoint_Pad_D1.0mm and is not in the parts list.
No existing net changes: each point joins its net by a label or a power symbol.

Close KiCad first. Commit first: git is the undo.
Run from the repo: python3 hardware/scripts/electronics_migrations/20261229T1600-sch-test_points.py
"""
import pathlib

DIR = pathlib.Path(__file__).resolve().parents[2] / "v1-electronics"
LIB = r"""		(symbol "Connector:TestPoint"
			(pin_numbers
				(hide yes)
			)
			(pin_names
				(offset 0.762)
				(hide yes)
			)
			(exclude_from_sim no)
			(in_bom yes)
			(on_board yes)
			(in_pos_files yes)
			(duplicate_pin_numbers_are_jumpers no)
			(property "Reference" "TP"
				(at 0 6.858 0)
				(show_name no)
				(do_not_autoplace no)
				(effects
					(font
						(size 1.27 1.27)
					)
				)
			)
			(property "Value" "TestPoint"
				(at 0 5.08 0)
				(show_name no)
				(do_not_autoplace no)
				(effects
					(font
						(size 1.27 1.27)
					)
				)
			)
			(property "Footprint" ""
				(at 5.08 0 0)
				(show_name no)
				(do_not_autoplace no)
				(hide yes)
				(effects
					(font
						(size 1.27 1.27)
					)
				)
			)
			(property "Datasheet" ""
				(at 5.08 0 0)
				(show_name no)
				(do_not_autoplace no)
				(hide yes)
				(effects
					(font
						(size 1.27 1.27)
					)
				)
			)
			(property "Description" "test point"
				(at 0 0 0)
				(show_name no)
				(do_not_autoplace no)
				(hide yes)
				(effects
					(font
						(size 1.27 1.27)
					)
				)
			)
			(property "ki_keywords" "test point tp"
				(at 0 0 0)
				(show_name no)
				(do_not_autoplace no)
				(hide yes)
				(effects
					(font
						(size 1.27 1.27)
					)
				)
			)
			(property "ki_fp_filters" "Pin* Test*"
				(at 0 0 0)
				(show_name no)
				(do_not_autoplace no)
				(hide yes)
				(effects
					(font
						(size 1.27 1.27)
					)
				)
			)
			(symbol "TestPoint_0_1"
				(circle
					(center 0 3.302)
					(radius 0.762)
					(stroke
						(width 0)
						(type default)
					)
					(fill
						(type none)
					)
				)
			)
			(symbol "TestPoint_1_1"
				(pin passive line
					(at 0 0 90)
					(length 2.54)
					(name "1"
						(effects
							(font
								(size 1.27 1.27)
							)
						)
					)
					(number "1"
						(effects
							(font
								(size 1.27 1.27)
							)
						)
					)
				)
			)
			(embedded_fonts no)
		)
"""
ADD = {
    "power.kicad_sch": r"""	(text "Test points"
		(exclude_from_sim no)
		(at 464.82 212.09 0)
		(effects
			(font
				(size 2 2)
				(thickness 0.25)
			)
			(justify left)
		)
		(uuid "1c1a9219-602e-4ab1-96dc-c4328ee9e054")
	)
	(wire
		(pts
			(xy 469.9 222.25) (xy 485.14 222.25)
		)
		(stroke
			(width 0)
			(type default)
		)
		(uuid "ab4517f9-7b4d-4c55-9e4c-e123dbee8166")
	)
	(label "USB.D+"
		(at 469.9 222.25 0)
		(effects
			(font
				(size 1.27 1.27)
			)
			(justify left bottom)
		)
		(uuid "0ca38c8d-9354-42d8-9f33-96d4e9d85f10")
	)
	(symbol
		(lib_id "Connector:TestPoint")
		(at 485.14 222.25 0)
		(unit 1)
		(body_style 1)
		(exclude_from_sim no)
		(in_bom no)
		(on_board yes)
		(in_pos_files no)
		(dnp no)
		(uuid "96eb632d-bdc1-4ce7-a59b-8489904edcb4")
		(property "Reference" "TP1"
			(at 487.68 218.44 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Value" "D+"
			(at 487.68 220.98 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Footprint" "TestPoint:TestPoint_Pad_D1.0mm"
			(at 485.14 222.25 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Datasheet" "~"
			(at 485.14 222.25 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Description" "test point"
			(at 485.14 222.25 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(pin "1"
			(uuid "4c26ecba-17d4-4a4b-bf49-3f93b9423f29")
		)
		(instances
			(project "slack"
				(path "/504df67f-9f45-483f-90c8-f14c049b6b02/a24a3d75-e466-4feb-b98a-50e4b7a182a1"
					(reference "TP1")
					(unit 1)
				)
			)
		)
	)
	(wire
		(pts
			(xy 469.9 229.87) (xy 485.14 229.87)
		)
		(stroke
			(width 0)
			(type default)
		)
		(uuid "4169b66e-e574-496f-bd34-6843ae9a5ccb")
	)
	(label "USB.D-"
		(at 469.9 229.87 0)
		(effects
			(font
				(size 1.27 1.27)
			)
			(justify left bottom)
		)
		(uuid "76e373d8-bc42-4149-ae97-bcc6d564ff6f")
	)
	(symbol
		(lib_id "Connector:TestPoint")
		(at 485.14 229.87 0)
		(unit 1)
		(body_style 1)
		(exclude_from_sim no)
		(in_bom no)
		(on_board yes)
		(in_pos_files no)
		(dnp no)
		(uuid "cf69148e-1622-4acc-8724-97cec9c9f829")
		(property "Reference" "TP2"
			(at 487.68 226.06 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Value" "D-"
			(at 487.68 228.6 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Footprint" "TestPoint:TestPoint_Pad_D1.0mm"
			(at 485.14 229.87 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Datasheet" "~"
			(at 485.14 229.87 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Description" "test point"
			(at 485.14 229.87 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(pin "1"
			(uuid "771006de-967d-4543-9fc8-068bbbce5af1")
		)
		(instances
			(project "slack"
				(path "/504df67f-9f45-483f-90c8-f14c049b6b02/a24a3d75-e466-4feb-b98a-50e4b7a182a1"
					(reference "TP2")
					(unit 1)
				)
			)
		)
	)
	(wire
		(pts
			(xy 469.9 237.49) (xy 485.14 237.49)
		)
		(stroke
			(width 0)
			(type default)
		)
		(uuid "4f94eb70-3225-440f-ac8e-3f2da85593c4")
	)
	(label "USB.CC1"
		(at 469.9 237.49 0)
		(effects
			(font
				(size 1.27 1.27)
			)
			(justify left bottom)
		)
		(uuid "51b33b8d-c9e2-45ad-9cea-1d8248f6f3e4")
	)
	(symbol
		(lib_id "Connector:TestPoint")
		(at 485.14 237.49 0)
		(unit 1)
		(body_style 1)
		(exclude_from_sim no)
		(in_bom no)
		(on_board yes)
		(in_pos_files no)
		(dnp no)
		(uuid "6b93fb2e-edc3-4864-8293-00385faf18e8")
		(property "Reference" "TP3"
			(at 487.68 233.68 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Value" "CC1"
			(at 487.68 236.22 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Footprint" "TestPoint:TestPoint_Pad_D1.0mm"
			(at 485.14 237.49 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Datasheet" "~"
			(at 485.14 237.49 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Description" "test point"
			(at 485.14 237.49 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(pin "1"
			(uuid "ce13bac6-18c1-4f8d-8a98-5f51cf150a63")
		)
		(instances
			(project "slack"
				(path "/504df67f-9f45-483f-90c8-f14c049b6b02/a24a3d75-e466-4feb-b98a-50e4b7a182a1"
					(reference "TP3")
					(unit 1)
				)
			)
		)
	)
	(wire
		(pts
			(xy 469.9 245.11) (xy 485.14 245.11)
		)
		(stroke
			(width 0)
			(type default)
		)
		(uuid "cf36ce8b-63ab-4190-b615-2ccdb8b82edd")
	)
	(label "USB.CC2"
		(at 469.9 245.11 0)
		(effects
			(font
				(size 1.27 1.27)
			)
			(justify left bottom)
		)
		(uuid "c362ec91-8007-4cea-b7a5-c3a797dbda78")
	)
	(symbol
		(lib_id "Connector:TestPoint")
		(at 485.14 245.11 0)
		(unit 1)
		(body_style 1)
		(exclude_from_sim no)
		(in_bom no)
		(on_board yes)
		(in_pos_files no)
		(dnp no)
		(uuid "f7489c8c-a04f-4d3a-9db3-7f13b9aab456")
		(property "Reference" "TP4"
			(at 487.68 241.3 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Value" "CC2"
			(at 487.68 243.84 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Footprint" "TestPoint:TestPoint_Pad_D1.0mm"
			(at 485.14 245.11 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Datasheet" "~"
			(at 485.14 245.11 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Description" "test point"
			(at 485.14 245.11 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(pin "1"
			(uuid "4c5f515e-28bd-4e81-8b61-c76b8cb4eef1")
		)
		(instances
			(project "slack"
				(path "/504df67f-9f45-483f-90c8-f14c049b6b02/a24a3d75-e466-4feb-b98a-50e4b7a182a1"
					(reference "TP4")
					(unit 1)
				)
			)
		)
	)
	(wire
		(pts
			(xy 469.9 252.73) (xy 485.14 252.73)
		)
		(stroke
			(width 0)
			(type default)
		)
		(uuid "6eeb2f45-ff5d-468f-91b7-cba4af818c64")
	)
	(label "BATT"
		(at 469.9 252.73 0)
		(effects
			(font
				(size 1.27 1.27)
			)
			(justify left bottom)
		)
		(uuid "de48f126-5e03-43bb-9c94-0c277737c611")
	)
	(symbol
		(lib_id "Connector:TestPoint")
		(at 485.14 252.73 0)
		(unit 1)
		(body_style 1)
		(exclude_from_sim no)
		(in_bom no)
		(on_board yes)
		(in_pos_files no)
		(dnp no)
		(uuid "038b686d-e0cd-4d32-adda-d8669204b137")
		(property "Reference" "TP5"
			(at 487.68 248.92 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Value" "BATT"
			(at 487.68 251.46 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Footprint" "TestPoint:TestPoint_Pad_D1.0mm"
			(at 485.14 252.73 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Datasheet" "~"
			(at 485.14 252.73 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Description" "test point"
			(at 485.14 252.73 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(pin "1"
			(uuid "3aeac3c3-82e1-47b6-9159-f3b002626f1e")
		)
		(instances
			(project "slack"
				(path "/504df67f-9f45-483f-90c8-f14c049b6b02/a24a3d75-e466-4feb-b98a-50e4b7a182a1"
					(reference "TP5")
					(unit 1)
				)
			)
		)
	)
	(wire
		(pts
			(xy 469.9 260.35) (xy 485.14 260.35)
		)
		(stroke
			(width 0)
			(type default)
		)
		(uuid "58cc8cfc-ec46-429a-89df-6f29edc1f2ab")
	)
	(symbol
		(lib_id "power:+5F")
		(at 469.9 260.35 0)
		(unit 1)
		(body_style 1)
		(exclude_from_sim no)
		(in_bom yes)
		(on_board yes)
		(in_pos_files yes)
		(dnp no)
		(fields_autoplaced yes)
		(uuid "ec801f72-a0ee-4acc-a29c-1f77a175a8f0")
		(property "Reference" "#PWR0206"
			(at 469.9 264.16 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Value" "V_OUT_MP"
			(at 469.9 255.27 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Footprint" ""
			(at 469.9 260.35 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Datasheet" ""
			(at 469.9 260.35 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Description" "Power symbol creates a global label with name \"+5F\""
			(at 469.9 260.35 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(pin "1"
			(uuid "39222375-9c86-41e5-9a58-ddd79db5e8c1")
		)
		(instances
			(project "slack"
				(path "/504df67f-9f45-483f-90c8-f14c049b6b02/a24a3d75-e466-4feb-b98a-50e4b7a182a1"
					(reference "#PWR0206")
					(unit 1)
				)
			)
		)
	)
	(symbol
		(lib_id "Connector:TestPoint")
		(at 485.14 260.35 0)
		(unit 1)
		(body_style 1)
		(exclude_from_sim no)
		(in_bom no)
		(on_board yes)
		(in_pos_files no)
		(dnp no)
		(uuid "863ae8aa-9a8c-4520-9d02-2d515b43d044")
		(property "Reference" "TP6"
			(at 487.68 256.54 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Value" "SYS"
			(at 487.68 259.08 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Footprint" "TestPoint:TestPoint_Pad_D1.0mm"
			(at 485.14 260.35 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Datasheet" "~"
			(at 485.14 260.35 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Description" "test point"
			(at 485.14 260.35 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(pin "1"
			(uuid "b7aaca40-20f2-4da3-8f34-9b8cf77b8fe9")
		)
		(instances
			(project "slack"
				(path "/504df67f-9f45-483f-90c8-f14c049b6b02/a24a3d75-e466-4feb-b98a-50e4b7a182a1"
					(reference "TP6")
					(unit 1)
				)
			)
		)
	)
	(wire
		(pts
			(xy 469.9 267.97) (xy 485.14 267.97)
		)
		(stroke
			(width 0)
			(type default)
		)
		(uuid "faf6644e-8d7c-4a20-8198-696366760dc4")
	)
	(symbol
		(lib_id "power:+5F")
		(at 469.9 267.97 0)
		(unit 1)
		(body_style 1)
		(exclude_from_sim no)
		(in_bom yes)
		(on_board yes)
		(in_pos_files yes)
		(dnp no)
		(fields_autoplaced yes)
		(uuid "498e5102-586b-45aa-b76e-81004c9243a1")
		(property "Reference" "#PWR0207"
			(at 469.9 271.78 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Value" "V_IN_TPS"
			(at 469.9 262.89 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Footprint" ""
			(at 469.9 267.97 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Datasheet" ""
			(at 469.9 267.97 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Description" "Power symbol creates a global label with name \"+5F\""
			(at 469.9 267.97 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(pin "1"
			(uuid "5c7b54e6-8ec0-44bd-aa93-96dacec55bc4")
		)
		(instances
			(project "slack"
				(path "/504df67f-9f45-483f-90c8-f14c049b6b02/a24a3d75-e466-4feb-b98a-50e4b7a182a1"
					(reference "#PWR0207")
					(unit 1)
				)
			)
		)
	)
	(symbol
		(lib_id "Connector:TestPoint")
		(at 485.14 267.97 0)
		(unit 1)
		(body_style 1)
		(exclude_from_sim no)
		(in_bom no)
		(on_board yes)
		(in_pos_files no)
		(dnp no)
		(uuid "cf157e93-d380-461f-8261-943abfe74070")
		(property "Reference" "TP7"
			(at 487.68 264.16 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Value" "VIN"
			(at 487.68 266.7 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Footprint" "TestPoint:TestPoint_Pad_D1.0mm"
			(at 485.14 267.97 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Datasheet" "~"
			(at 485.14 267.97 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Description" "test point"
			(at 485.14 267.97 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(pin "1"
			(uuid "f8aead4a-4b74-4e9d-b609-748a460f81e1")
		)
		(instances
			(project "slack"
				(path "/504df67f-9f45-483f-90c8-f14c049b6b02/a24a3d75-e466-4feb-b98a-50e4b7a182a1"
					(reference "TP7")
					(unit 1)
				)
			)
		)
	)
	(wire
		(pts
			(xy 469.9 275.59) (xy 485.14 275.59)
		)
		(stroke
			(width 0)
			(type default)
		)
		(uuid "e503694f-b5be-4c8d-ae76-9efd58c2b709")
	)
	(symbol
		(lib_id "power:+5F")
		(at 469.9 275.59 0)
		(unit 1)
		(body_style 1)
		(exclude_from_sim no)
		(in_bom yes)
		(on_board yes)
		(in_pos_files yes)
		(dnp no)
		(fields_autoplaced yes)
		(uuid "d9a39550-e731-4351-b54d-7aae836fdccf")
		(property "Reference" "#PWR0208"
			(at 469.9 279.4 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Value" "+5V"
			(at 469.9 270.51 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Footprint" ""
			(at 469.9 275.59 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Datasheet" ""
			(at 469.9 275.59 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Description" "Power symbol creates a global label with name \"+5F\""
			(at 469.9 275.59 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(pin "1"
			(uuid "db84f0bd-f700-411c-a18c-affa54ceac1e")
		)
		(instances
			(project "slack"
				(path "/504df67f-9f45-483f-90c8-f14c049b6b02/a24a3d75-e466-4feb-b98a-50e4b7a182a1"
					(reference "#PWR0208")
					(unit 1)
				)
			)
		)
	)
	(symbol
		(lib_id "Connector:TestPoint")
		(at 485.14 275.59 0)
		(unit 1)
		(body_style 1)
		(exclude_from_sim no)
		(in_bom no)
		(on_board yes)
		(in_pos_files no)
		(dnp no)
		(uuid "91a344d1-6a84-4b3e-97f9-bc05beb6d8e7")
		(property "Reference" "TP8"
			(at 487.68 271.78 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Value" "5V"
			(at 487.68 274.32 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Footprint" "TestPoint:TestPoint_Pad_D1.0mm"
			(at 485.14 275.59 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Datasheet" "~"
			(at 485.14 275.59 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Description" "test point"
			(at 485.14 275.59 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(pin "1"
			(uuid "05e09cef-728c-4834-a02a-77575b157643")
		)
		(instances
			(project "slack"
				(path "/504df67f-9f45-483f-90c8-f14c049b6b02/a24a3d75-e466-4feb-b98a-50e4b7a182a1"
					(reference "TP8")
					(unit 1)
				)
			)
		)
	)
	(wire
		(pts
			(xy 469.9 283.21) (xy 485.14 283.21)
		)
		(stroke
			(width 0)
			(type default)
		)
		(uuid "4d68bb35-b393-4143-aa05-2f8d75a3ad9f")
	)
	(label "I2C1.SCL"
		(at 469.9 283.21 0)
		(effects
			(font
				(size 1.27 1.27)
			)
			(justify left bottom)
		)
		(uuid "36560b1c-e79d-4470-92f5-e00ccad3350f")
	)
	(symbol
		(lib_id "Connector:TestPoint")
		(at 485.14 283.21 0)
		(unit 1)
		(body_style 1)
		(exclude_from_sim no)
		(in_bom no)
		(on_board yes)
		(in_pos_files no)
		(dnp no)
		(uuid "f679f763-91df-404c-85eb-aec11b22414a")
		(property "Reference" "TP9"
			(at 487.68 279.4 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Value" "SCL"
			(at 487.68 281.94 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Footprint" "TestPoint:TestPoint_Pad_D1.0mm"
			(at 485.14 283.21 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Datasheet" "~"
			(at 485.14 283.21 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Description" "test point"
			(at 485.14 283.21 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(pin "1"
			(uuid "f04e1941-7c88-4374-9eed-673e2735a2f3")
		)
		(instances
			(project "slack"
				(path "/504df67f-9f45-483f-90c8-f14c049b6b02/a24a3d75-e466-4feb-b98a-50e4b7a182a1"
					(reference "TP9")
					(unit 1)
				)
			)
		)
	)
	(wire
		(pts
			(xy 469.9 290.83) (xy 485.14 290.83)
		)
		(stroke
			(width 0)
			(type default)
		)
		(uuid "ce66d149-311a-4977-8b07-eb98b1b155a9")
	)
	(label "I2C1.SDA"
		(at 469.9 290.83 0)
		(effects
			(font
				(size 1.27 1.27)
			)
			(justify left bottom)
		)
		(uuid "317c0f0c-ce73-4586-a95f-0aea6da7a74a")
	)
	(symbol
		(lib_id "Connector:TestPoint")
		(at 485.14 290.83 0)
		(unit 1)
		(body_style 1)
		(exclude_from_sim no)
		(in_bom no)
		(on_board yes)
		(in_pos_files no)
		(dnp no)
		(uuid "dc8c2b6b-97ba-419f-adeb-3f2e6b4930d7")
		(property "Reference" "TP10"
			(at 487.68 287.02 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Value" "SDA"
			(at 487.68 289.56 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Footprint" "TestPoint:TestPoint_Pad_D1.0mm"
			(at 485.14 290.83 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Datasheet" "~"
			(at 485.14 290.83 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Description" "test point"
			(at 485.14 290.83 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(pin "1"
			(uuid "e6295c7a-3eac-41cc-b26e-35fa78a75ce5")
		)
		(instances
			(project "slack"
				(path "/504df67f-9f45-483f-90c8-f14c049b6b02/a24a3d75-e466-4feb-b98a-50e4b7a182a1"
					(reference "TP10")
					(unit 1)
				)
			)
		)
	)
	(wire
		(pts
			(xy 469.9 298.45) (xy 485.14 298.45)
		)
		(stroke
			(width 0)
			(type default)
		)
		(uuid "a190b3d5-8b0e-4bdc-98a9-0dfef30580aa")
	)
	(symbol
		(lib_id "power:+3.3V")
		(at 469.9 298.45 0)
		(unit 1)
		(body_style 1)
		(exclude_from_sim no)
		(in_bom yes)
		(on_board yes)
		(in_pos_files yes)
		(dnp no)
		(fields_autoplaced yes)
		(uuid "ca248ac3-f844-4a5f-9189-3c0ef22a1b2a")
		(property "Reference" "#PWR0209"
			(at 469.9 302.26 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Value" "V_BUS"
			(at 469.9 293.37 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Footprint" ""
			(at 469.9 298.45 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Datasheet" ""
			(at 469.9 298.45 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Description" "Power symbol creates a global label with name \"+3.3V\""
			(at 469.9 298.45 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(pin "1"
			(uuid "135ad7ec-66f9-4ad5-a6f9-c4a120e3ab98")
		)
		(instances
			(project "slack"
				(path "/504df67f-9f45-483f-90c8-f14c049b6b02/a24a3d75-e466-4feb-b98a-50e4b7a182a1"
					(reference "#PWR0209")
					(unit 1)
				)
			)
		)
	)
	(symbol
		(lib_id "Connector:TestPoint")
		(at 485.14 298.45 0)
		(unit 1)
		(body_style 1)
		(exclude_from_sim no)
		(in_bom no)
		(on_board yes)
		(in_pos_files no)
		(dnp no)
		(uuid "dee8e6a8-27c2-43ec-80dc-afad2ecbcd72")
		(property "Reference" "TP11"
			(at 487.68 294.64 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Value" "VBUS"
			(at 487.68 297.18 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Footprint" "TestPoint:TestPoint_Pad_D1.0mm"
			(at 485.14 298.45 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Datasheet" "~"
			(at 485.14 298.45 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Description" "test point"
			(at 485.14 298.45 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(pin "1"
			(uuid "5b956759-933b-4be3-bf15-8a14f4a140df")
		)
		(instances
			(project "slack"
				(path "/504df67f-9f45-483f-90c8-f14c049b6b02/a24a3d75-e466-4feb-b98a-50e4b7a182a1"
					(reference "TP11")
					(unit 1)
				)
			)
		)
	)
""",
    "controller.kicad_sch": r"""	(text "Test points"
		(exclude_from_sim no)
		(at 129.54 17.78 0)
		(effects
			(font
				(size 2 2)
				(thickness 0.25)
			)
			(justify left)
		)
		(uuid "af96ee03-4a67-42c9-a879-05b6c64d7d52")
	)
	(wire
		(pts
			(xy 134.62 27.94) (xy 170.18 27.94)
		)
		(stroke
			(width 0)
			(type default)
		)
		(uuid "08367ccb-f1b9-4b55-981b-285b3ae2ac84")
	)
	(label "~{ChargingChipInterrupt}"
		(at 134.62 27.94 0)
		(effects
			(font
				(size 1.27 1.27)
			)
			(justify left bottom)
		)
		(uuid "d09ca18f-8056-4acb-b5d9-a6a14144fc93")
	)
	(symbol
		(lib_id "Connector:TestPoint")
		(at 170.18 27.94 0)
		(unit 1)
		(body_style 1)
		(exclude_from_sim no)
		(in_bom no)
		(on_board yes)
		(in_pos_files no)
		(dnp no)
		(uuid "e2adfe66-2913-41b9-a1c3-824c8ef279a4")
		(property "Reference" "TP12"
			(at 172.72 24.13 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Value" "INT"
			(at 172.72 26.67 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Footprint" "TestPoint:TestPoint_Pad_D1.0mm"
			(at 170.18 27.94 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Datasheet" "~"
			(at 170.18 27.94 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Description" "test point"
			(at 170.18 27.94 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(pin "1"
			(uuid "ec27c657-ecee-43df-9aa3-1da9d6dd50f2")
		)
		(instances
			(project "slack"
				(path "/504df67f-9f45-483f-90c8-f14c049b6b02/af928721-79e0-4dbd-9302-cd57a57ce5a4"
					(reference "TP12")
					(unit 1)
				)
			)
		)
	)
	(wire
		(pts
			(xy 134.62 35.56) (xy 170.18 35.56)
		)
		(stroke
			(width 0)
			(type default)
		)
		(uuid "b11414b4-0594-46c3-a3ae-7390bf699d46")
	)
	(symbol
		(lib_id "power:VDD")
		(at 134.62 35.56 0)
		(unit 1)
		(body_style 1)
		(exclude_from_sim no)
		(in_bom yes)
		(on_board yes)
		(in_pos_files yes)
		(dnp no)
		(fields_autoplaced yes)
		(uuid "ef360466-3250-4659-a848-580717ed0eb3")
		(property "Reference" "#PWR0210"
			(at 134.62 39.37 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Value" "V_REG0"
			(at 134.62 30.48 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Footprint" ""
			(at 134.62 35.56 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Datasheet" ""
			(at 134.62 35.56 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Description" "Power symbol creates a global label with name \"VDD\""
			(at 134.62 35.56 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(pin "1"
			(uuid "8ea88b43-1873-46d8-86fa-3bd1e2310cf4")
		)
		(instances
			(project "slack"
				(path "/504df67f-9f45-483f-90c8-f14c049b6b02/af928721-79e0-4dbd-9302-cd57a57ce5a4"
					(reference "#PWR0210")
					(unit 1)
				)
			)
		)
	)
	(symbol
		(lib_id "Connector:TestPoint")
		(at 170.18 35.56 0)
		(unit 1)
		(body_style 1)
		(exclude_from_sim no)
		(in_bom no)
		(on_board yes)
		(in_pos_files no)
		(dnp no)
		(uuid "0269f772-cab4-4c9f-8557-5dfa43c1279c")
		(property "Reference" "TP13"
			(at 172.72 31.75 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Value" "VREG"
			(at 172.72 34.29 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Footprint" "TestPoint:TestPoint_Pad_D1.0mm"
			(at 170.18 35.56 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Datasheet" "~"
			(at 170.18 35.56 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Description" "test point"
			(at 170.18 35.56 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(pin "1"
			(uuid "a5234a20-969d-445e-b598-2e0ba5fe92f8")
		)
		(instances
			(project "slack"
				(path "/504df67f-9f45-483f-90c8-f14c049b6b02/af928721-79e0-4dbd-9302-cd57a57ce5a4"
					(reference "TP13")
					(unit 1)
				)
			)
		)
	)
""",
    "led_matrix.kicad_sch": r"""	(text "Test points"
		(exclude_from_sim no)
		(at 1167.13 17.78 0)
		(effects
			(font
				(size 2 2)
				(thickness 0.25)
			)
			(justify left)
		)
		(uuid "8071b36c-9e8b-43b2-8d2b-b0d892697d84")
	)
	(wire
		(pts
			(xy 1172.21 27.94) (xy 1207.77 27.94)
		)
		(stroke
			(width 0)
			(type default)
		)
		(uuid "e255ff2a-9a56-4baf-b346-4b1ba94c25b4")
	)
	(label "~{Chip1Interrupt}"
		(at 1172.21 27.94 0)
		(effects
			(font
				(size 1.27 1.27)
			)
			(justify left bottom)
		)
		(uuid "fbe4422d-d63e-4bff-a841-d61864d7e6fa")
	)
	(symbol
		(lib_id "Connector:TestPoint")
		(at 1207.77 27.94 0)
		(unit 1)
		(body_style 1)
		(exclude_from_sim no)
		(in_bom no)
		(on_board yes)
		(in_pos_files no)
		(dnp no)
		(uuid "bf173bb6-d960-4de6-946a-48b787b420e3")
		(property "Reference" "TP14"
			(at 1210.31 24.13 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Value" "INT1"
			(at 1210.31 26.67 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Footprint" "TestPoint:TestPoint_Pad_D1.0mm"
			(at 1207.77 27.94 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Datasheet" "~"
			(at 1207.77 27.94 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Description" "test point"
			(at 1207.77 27.94 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(pin "1"
			(uuid "19f43a90-3cff-4ee5-a3cc-ca776887a747")
		)
		(instances
			(project "slack"
				(path "/504df67f-9f45-483f-90c8-f14c049b6b02/db75d338-3a03-4feb-a76e-be79011cbec0"
					(reference "TP14")
					(unit 1)
				)
			)
		)
	)
	(wire
		(pts
			(xy 1172.21 35.56) (xy 1207.77 35.56)
		)
		(stroke
			(width 0)
			(type default)
		)
		(uuid "8be84474-d162-4bbc-8328-fc5bbb1afdac")
	)
	(label "~{Chip2Interrupt}"
		(at 1172.21 35.56 0)
		(effects
			(font
				(size 1.27 1.27)
			)
			(justify left bottom)
		)
		(uuid "a6f88aeb-63ab-43cc-8297-b423095bab33")
	)
	(symbol
		(lib_id "Connector:TestPoint")
		(at 1207.77 35.56 0)
		(unit 1)
		(body_style 1)
		(exclude_from_sim no)
		(in_bom no)
		(on_board yes)
		(in_pos_files no)
		(dnp no)
		(uuid "d1a0b47f-e43e-44bb-8701-aced6744309e")
		(property "Reference" "TP15"
			(at 1210.31 31.75 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Value" "INT2"
			(at 1210.31 34.29 0)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
				(justify left)
			)
		)
		(property "Footprint" "TestPoint:TestPoint_Pad_D1.0mm"
			(at 1207.77 35.56 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Datasheet" "~"
			(at 1207.77 35.56 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(property "Description" "test point"
			(at 1207.77 35.56 0)
			(hide yes)
			(show_name no)
			(do_not_autoplace no)
			(effects
				(font
					(size 1.27 1.27)
				)
			)
		)
		(pin "1"
			(uuid "8996d57c-62d8-471c-a880-73a855a93823")
		)
		(instances
			(project "slack"
				(path "/504df67f-9f45-483f-90c8-f14c049b6b02/db75d338-3a03-4feb-a76e-be79011cbec0"
					(reference "TP15")
					(unit 1)
				)
			)
		)
	)
""",
}

for name, block in ADD.items():
    f = DIR / name
    s = f.read_text()
    assert "Connector:TestPoint" not in s, "test points are already in " + name
    s = s.replace("\n\t(lib_symbols\n", "\n\t(lib_symbols\n" + LIB, 1)
    k = s.rstrip().rindex("\n") + 1  # start of the last line, the closing bracket
    f.write_text(s[:k] + block + s[k:])
    print(name, block.count('(lib_id "Connector:TestPoint")'), "test points")
