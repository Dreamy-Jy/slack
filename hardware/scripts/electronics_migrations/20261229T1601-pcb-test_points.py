"""Add the 15 test pads (TP1 to TP15) to slack.kicad_pcb.

What it does (text edits only, no part moves):
Adds 15 footprints TestPoint:TestPoint_Pad_D1.0mm on the front side. Each one has its net,
the link to its schematic symbol, a hidden name (TP1...) and its value as a cut-out
silkscreen tag (D+, D-, CC1, CC2, BATT, SYS, VIN, 5V, SCL, SDA, VBUS, INT, VREG, INT1, INT2).
The pads have no tracks. Move them where you want, then route them.

Run 20261229T1600-sch-test_points.py first. Save the board and close KiCad first.
Commit first: git is the undo.
Run from the repo: python3 hardware/scripts/electronics_migrations/20261229T1601-pcb-test_points.py
"""
import pathlib

BOARD = pathlib.Path(__file__).resolve().parents[2] / "v1-electronics" / "slack.kicad_pcb"
PADS = r"""	(footprint "TestPoint:TestPoint_Pad_D1.0mm"
		(layer "F.Cu")
		(uuid "14e7a48f-8aa5-436d-bdd8-0e7d29b50744")
		(at 186.5 36)
		(descr "SMD pad as test Point, diameter 1.0mm")
		(tags "test point SMD pad")
		(property "Reference" "TP10"
			(at 0 -1.448 0)
			(layer "F.SilkS")
			(hide yes)
			(uuid "47efc43f-be6e-45fa-b87e-c5c3a8019e24")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Value" "SDA"
			(at -2.122699 0 0)
			(layer "F.SilkS" knockout)
			(uuid "fd047bef-a61a-4358-9afd-06b67b4bf342")
			(effects
				(font
					(size 0.8 0.8)
					(thickness 0.16)
					(bold yes)
				)
			)
		)
		(property "Datasheet" "~"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "a95dba75-f6fb-441b-9962-aa66794cd113")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Description" "test point"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "76833730-ce13-4c28-add5-3f137f2a05e1")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(path "/a24a3d75-e466-4feb-b98a-50e4b7a182a1/dc8c2b6b-97ba-419f-adeb-3f2e6b4930d7")
		(attr smd exclude_from_pos_files exclude_from_bom)
		(duplicate_pad_numbers_are_jumpers no)
		(fp_circle
			(center 0 0)
			(end 0 0.7)
			(stroke
				(width 0.12)
				(type solid)
			)
			(fill no)
			(layer "F.SilkS")
			(uuid "924b6068-4385-45f9-9a56-8ddc0c47ef7e")
		)
		(fp_circle
			(center 0 0)
			(end 1 0)
			(stroke
				(width 0.05)
				(type solid)
			)
			(fill no)
			(layer "F.CrtYd")
			(uuid "a583d6ba-295b-40b0-8145-9e8891a8b682")
		)
		(fp_text user "${REFERENCE}"
			(at 0 -1.45 0)
			(layer "F.Fab")
			(uuid "f4451eb1-6cf3-4506-8484-21f65a72c1be")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(pad "1" smd circle
			(at 0 0)
			(size 1 1)
			(layers "F.Cu" "F.Mask")
			(net "/LED Matricies/I2C1.SDA")
			(uuid "1f61296e-0b31-42d7-9311-fdd57bdfef35")
		)
		(embedded_fonts no)
	)
	(footprint "TestPoint:TestPoint_Pad_D1.0mm"
		(layer "F.Cu")
		(uuid "1be0dd16-9f71-4d0a-8d87-8c7459a211c5")
		(at 189 36)
		(descr "SMD pad as test Point, diameter 1.0mm")
		(tags "test point SMD pad")
		(property "Reference" "TP9"
			(at 0 -1.448 0)
			(layer "F.SilkS")
			(hide yes)
			(uuid "cb22cd7b-66d9-4610-be92-e4c5d7259152")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Value" "SCL"
			(at 0 1.587689 0)
			(layer "F.SilkS" knockout)
			(uuid "3856cbe4-3dec-4533-9bad-bf3064856436")
			(effects
				(font
					(size 0.8 0.8)
					(thickness 0.16)
					(bold yes)
				)
			)
		)
		(property "Datasheet" "~"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "54a62fe2-b1ea-4507-9f33-880f60fb2256")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Description" "test point"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "8d5ef60f-1aa0-4c50-b47b-2df72e0d501c")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(path "/a24a3d75-e466-4feb-b98a-50e4b7a182a1/f679f763-91df-404c-85eb-aec11b22414a")
		(attr smd exclude_from_pos_files exclude_from_bom)
		(duplicate_pad_numbers_are_jumpers no)
		(fp_circle
			(center 0 0)
			(end 0 0.7)
			(stroke
				(width 0.12)
				(type solid)
			)
			(fill no)
			(layer "F.SilkS")
			(uuid "72211da8-bd82-4b37-a9ce-0b2e9ce4171d")
		)
		(fp_circle
			(center 0 0)
			(end 1 0)
			(stroke
				(width 0.05)
				(type solid)
			)
			(fill no)
			(layer "F.CrtYd")
			(uuid "fef184ab-8daf-4f38-8cdd-ffbf5461687d")
		)
		(fp_text user "${REFERENCE}"
			(at 0 -1.45 0)
			(layer "F.Fab")
			(uuid "e06bf321-0eb5-4ef8-8fdc-4281ebd3b60f")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(pad "1" smd circle
			(at 0 0)
			(size 1 1)
			(layers "F.Cu" "F.Mask")
			(net "/LED Matricies/I2C1.SCL")
			(uuid "a4473dd3-92b5-4f1b-b466-bab85e0fae33")
		)
		(embedded_fonts no)
	)
	(footprint "TestPoint:TestPoint_Pad_D1.0mm"
		(layer "F.Cu")
		(uuid "21bd3a49-d89e-4192-9cd8-63c5a0c0dab6")
		(at 225 29.5)
		(descr "SMD pad as test Point, diameter 1.0mm")
		(tags "test point SMD pad")
		(property "Reference" "TP15"
			(at 0 -1.448 0)
			(layer "F.SilkS")
			(hide yes)
			(uuid "51fa467f-41db-4901-a7a2-00be061cfc71")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Value" "INT2"
			(at -2.294127 0 0)
			(layer "F.SilkS" knockout)
			(uuid "13143357-e220-48b0-9f7d-2de9bc7080fb")
			(effects
				(font
					(size 0.8 0.8)
					(thickness 0.16)
					(bold yes)
				)
			)
		)
		(property "Datasheet" "~"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "2ca86ef8-f9ac-4935-a69f-2019b5e09d99")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Description" "test point"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "864c3985-9745-47ec-b792-d8d1f1a4cf56")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(path "/db75d338-3a03-4feb-a76e-be79011cbec0/d1a0b47f-e43e-44bb-8701-aced6744309e")
		(attr smd exclude_from_pos_files exclude_from_bom)
		(duplicate_pad_numbers_are_jumpers no)
		(fp_circle
			(center 0 0)
			(end 0 0.7)
			(stroke
				(width 0.12)
				(type solid)
			)
			(fill no)
			(layer "F.SilkS")
			(uuid "6524df11-fb60-4a03-b880-d26620c1e207")
		)
		(fp_circle
			(center 0 0)
			(end 1 0)
			(stroke
				(width 0.05)
				(type solid)
			)
			(fill no)
			(layer "F.CrtYd")
			(uuid "4d91e691-1038-4d43-9335-e5a7b29c4ffb")
		)
		(fp_text user "${REFERENCE}"
			(at 0 -1.45 0)
			(layer "F.Fab")
			(uuid "ac73ee26-427a-453e-9ca8-ab815344ced6")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(pad "1" smd circle
			(at 0 0)
			(size 1 1)
			(layers "F.Cu" "F.Mask")
			(net "/LED Matricies/~{Chip2Interrupt}")
			(uuid "72cd7af2-3bdc-4f89-8f84-771511bf1879")
		)
		(embedded_fonts no)
	)
	(footprint "TestPoint:TestPoint_Pad_D1.0mm"
		(layer "F.Cu")
		(uuid "354d5049-adf8-4a17-9d55-5141e98f9249")
		(at 199.5 52)
		(descr "SMD pad as test Point, diameter 1.0mm")
		(tags "test point SMD pad")
		(property "Reference" "TP5"
			(at 0 -1.448 0)
			(layer "F.SilkS")
			(hide yes)
			(uuid "9dc187a6-fe6b-44f0-a606-faf95c82b06c")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Value" "BATT"
			(at -2.35127 0 0)
			(layer "F.SilkS" knockout)
			(uuid "57a795d5-612c-4d8c-89bf-e32b99b31b63")
			(effects
				(font
					(size 0.8 0.8)
					(thickness 0.16)
					(bold yes)
				)
			)
		)
		(property "Datasheet" "~"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "8cf2a94d-84db-45a0-8cbb-832f53d8ed38")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Description" "test point"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "be141bda-8c49-4813-ac07-807c34092bc1")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(path "/a24a3d75-e466-4feb-b98a-50e4b7a182a1/038b686d-e0cd-4d32-adda-d8669204b137")
		(attr smd exclude_from_pos_files exclude_from_bom)
		(duplicate_pad_numbers_are_jumpers no)
		(fp_circle
			(center 0 0)
			(end 0 0.7)
			(stroke
				(width 0.12)
				(type solid)
			)
			(fill no)
			(layer "F.SilkS")
			(uuid "32b6c125-ee3c-444f-8d25-897c6e6f681a")
		)
		(fp_circle
			(center 0 0)
			(end 1 0)
			(stroke
				(width 0.05)
				(type solid)
			)
			(fill no)
			(layer "F.CrtYd")
			(uuid "5cf60b2d-5217-4759-aaa9-5682f9692543")
		)
		(fp_text user "${REFERENCE}"
			(at 0 -1.45 0)
			(layer "F.Fab")
			(uuid "5222c035-d372-477b-9f02-55a261ad9bfa")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(pad "1" smd circle
			(at 0 0)
			(size 1 1)
			(layers "F.Cu" "F.Mask")
			(net "/Power Train/BATT")
			(uuid "2b75e798-faf8-4b65-9a69-7ac960e30a75")
		)
		(embedded_fonts no)
	)
	(footprint "TestPoint:TestPoint_Pad_D1.0mm"
		(layer "F.Cu")
		(uuid "50e8f26d-cd57-4633-a3cf-6d8dba57987d")
		(at 172 39)
		(descr "SMD pad as test Point, diameter 1.0mm")
		(tags "test point SMD pad")
		(property "Reference" "TP8"
			(at 0 -1.448 0)
			(layer "F.SilkS")
			(hide yes)
			(uuid "9b1232f4-c1c1-421e-81d5-b88611797e63")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Value" "5V"
			(at -1.722699 0 0)
			(layer "F.SilkS" knockout)
			(uuid "abb3951d-d42c-4270-8d12-2952259c8d52")
			(effects
				(font
					(size 0.8 0.8)
					(thickness 0.16)
					(bold yes)
				)
			)
		)
		(property "Datasheet" "~"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "73f364c1-9a5f-427b-842d-8a5d7bb8156e")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Description" "test point"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "f3437eab-c368-47d5-9dd2-c9f120bbc8c5")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(path "/a24a3d75-e466-4feb-b98a-50e4b7a182a1/91a344d1-6a84-4b3e-97f9-bc05beb6d8e7")
		(attr smd exclude_from_pos_files exclude_from_bom)
		(duplicate_pad_numbers_are_jumpers no)
		(fp_circle
			(center 0 0)
			(end 0 0.7)
			(stroke
				(width 0.12)
				(type solid)
			)
			(fill no)
			(layer "F.SilkS")
			(uuid "d1bdcc66-dac8-4ac3-b230-29f61b82902f")
		)
		(fp_circle
			(center 0 0)
			(end 1 0)
			(stroke
				(width 0.05)
				(type solid)
			)
			(fill no)
			(layer "F.CrtYd")
			(uuid "348a5c67-a05a-46d5-9747-28478018a1ce")
		)
		(fp_text user "${REFERENCE}"
			(at 0 -1.45 0)
			(layer "F.Fab")
			(uuid "047ff3ad-9be6-4ab7-9066-137d445f768c")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(pad "1" smd circle
			(at 0 0)
			(size 1 1)
			(layers "F.Cu" "F.Mask")
			(net "+5V")
			(uuid "826de5a7-5ab3-4ec6-849c-9221e02a024e")
		)
		(embedded_fonts no)
	)
	(footprint "TestPoint:TestPoint_Pad_D1.0mm"
		(layer "F.Cu")
		(uuid "53b5d7ee-d41c-4b6e-be94-c26eb2b01344")
		(at 182.5 28.5)
		(descr "SMD pad as test Point, diameter 1.0mm")
		(tags "test point SMD pad")
		(property "Reference" "TP3"
			(at 0 -1.448 0)
			(layer "F.SilkS")
			(hide yes)
			(uuid "312e50f8-d93b-4332-a9d0-2940b451e813")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Value" "CC1"
			(at 0 1.587689 0)
			(layer "F.SilkS" knockout)
			(uuid "3e3e8c11-e6d3-4830-98eb-1ffdc5b90e01")
			(effects
				(font
					(size 0.8 0.8)
					(thickness 0.16)
					(bold yes)
				)
			)
		)
		(property "Datasheet" "~"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "a0088a93-fdce-43f5-80ba-a6f47addffef")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Description" "test point"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "75cc8192-54c0-4175-8117-16cc49654c40")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(path "/a24a3d75-e466-4feb-b98a-50e4b7a182a1/6b93fb2e-edc3-4864-8293-00385faf18e8")
		(attr smd exclude_from_pos_files exclude_from_bom)
		(duplicate_pad_numbers_are_jumpers no)
		(fp_circle
			(center 0 0)
			(end 0 0.7)
			(stroke
				(width 0.12)
				(type solid)
			)
			(fill no)
			(layer "F.SilkS")
			(uuid "f126be03-dd68-45e0-8569-c221ede5336b")
		)
		(fp_circle
			(center 0 0)
			(end 1 0)
			(stroke
				(width 0.05)
				(type solid)
			)
			(fill no)
			(layer "F.CrtYd")
			(uuid "a96a51fa-fb70-42da-9aae-41d5f5871c5b")
		)
		(fp_text user "${REFERENCE}"
			(at 0 -1.45 0)
			(layer "F.Fab")
			(uuid "42d8728c-e193-4b97-b810-85fffcaa7299")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(pad "1" smd circle
			(at 0 0)
			(size 1 1)
			(layers "F.Cu" "F.Mask")
			(net "/MCU/USB.CC1")
			(uuid "e090a357-8df6-4edf-b2a1-6e595c3934f5")
		)
		(embedded_fonts no)
	)
	(footprint "TestPoint:TestPoint_Pad_D1.0mm"
		(layer "F.Cu")
		(uuid "635e26e8-36d4-4ff7-ac33-3e17f7784c0a")
		(at 197 49)
		(descr "SMD pad as test Point, diameter 1.0mm")
		(tags "test point SMD pad")
		(property "Reference" "TP6"
			(at 0 -1.448 0)
			(layer "F.SilkS")
			(hide yes)
			(uuid "ef5bb51a-4156-4694-a4eb-3eca137c3425")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Value" "SYS"
			(at 2.103651 0 0)
			(layer "F.SilkS" knockout)
			(uuid "6c462206-373e-4710-a8db-e2c8a5f6fe15")
			(effects
				(font
					(size 0.8 0.8)
					(thickness 0.16)
					(bold yes)
				)
			)
		)
		(property "Datasheet" "~"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "0603f8c1-1726-4208-84fc-69aab68f01ca")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Description" "test point"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "7beb46ee-45e2-4a9c-9349-4e0f6e846860")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(path "/a24a3d75-e466-4feb-b98a-50e4b7a182a1/863ae8aa-9a8c-4520-9d02-2d515b43d044")
		(attr smd exclude_from_pos_files exclude_from_bom)
		(duplicate_pad_numbers_are_jumpers no)
		(fp_circle
			(center 0 0)
			(end 0 0.7)
			(stroke
				(width 0.12)
				(type solid)
			)
			(fill no)
			(layer "F.SilkS")
			(uuid "00b99f3f-b169-43fc-a155-eeb71f3fda7b")
		)
		(fp_circle
			(center 0 0)
			(end 1 0)
			(stroke
				(width 0.05)
				(type solid)
			)
			(fill no)
			(layer "F.CrtYd")
			(uuid "18bedb33-f102-474d-bb2b-d81d2aa9d448")
		)
		(fp_text user "${REFERENCE}"
			(at 0 -1.45 0)
			(layer "F.Fab")
			(uuid "c81de03e-ed0b-4f09-842c-38c0d553e6a2")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(pad "1" smd circle
			(at 0 0)
			(size 1 1)
			(layers "F.Cu" "F.Mask")
			(net "V_OUT_MP")
			(uuid "43806300-271d-4850-ac7e-05dc43bf4175")
		)
		(embedded_fonts no)
	)
	(footprint "TestPoint:TestPoint_Pad_D1.0mm"
		(layer "F.Cu")
		(uuid "7198d73f-97a0-4799-abfa-c5422c87f637")
		(at 183.5 32)
		(descr "SMD pad as test Point, diameter 1.0mm")
		(tags "test point SMD pad")
		(property "Reference" "TP4"
			(at 0 -1.448 0)
			(layer "F.SilkS")
			(hide yes)
			(uuid "36261fa8-4ab1-44a6-8aaf-0be4032cf5bc")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Value" "CC2"
			(at 0 1.587689 0)
			(layer "F.SilkS" knockout)
			(uuid "3b2b4ca1-7521-4971-a84d-9cd91323e725")
			(effects
				(font
					(size 0.8 0.8)
					(thickness 0.16)
					(bold yes)
				)
			)
		)
		(property "Datasheet" "~"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "d7d6e85f-125c-4967-85b3-29020fccc57f")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Description" "test point"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "d5c94c9c-8d9d-45b2-b254-0b4d8976b339")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(path "/a24a3d75-e466-4feb-b98a-50e4b7a182a1/f7489c8c-a04f-4d3a-9db3-7f13b9aab456")
		(attr smd exclude_from_pos_files exclude_from_bom)
		(duplicate_pad_numbers_are_jumpers no)
		(fp_circle
			(center 0 0)
			(end 0 0.7)
			(stroke
				(width 0.12)
				(type solid)
			)
			(fill no)
			(layer "F.SilkS")
			(uuid "8df512f7-b338-4e80-8e8f-2fa17ff45ea9")
		)
		(fp_circle
			(center 0 0)
			(end 1 0)
			(stroke
				(width 0.05)
				(type solid)
			)
			(fill no)
			(layer "F.CrtYd")
			(uuid "60eec0ea-6a40-4926-8d59-22ae6290aa93")
		)
		(fp_text user "${REFERENCE}"
			(at 0 -1.45 0)
			(layer "F.Fab")
			(uuid "c7f11768-bc50-4eee-a9e8-c3d5e5d75dd9")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(pad "1" smd circle
			(at 0 0)
			(size 1 1)
			(layers "F.Cu" "F.Mask")
			(net "/MCU/USB.CC2")
			(uuid "01faee7f-7f0f-421e-9bab-3318b42d867f")
		)
		(embedded_fonts no)
	)
	(footprint "TestPoint:TestPoint_Pad_D1.0mm"
		(layer "F.Cu")
		(uuid "9208cb75-1e80-4ac4-aa22-f7c675905ce3")
		(at 210 41.5)
		(descr "SMD pad as test Point, diameter 1.0mm")
		(tags "test point SMD pad")
		(property "Reference" "TP12"
			(at 0 -1.448 0)
			(layer "F.SilkS")
			(hide yes)
			(uuid "4d13c11b-533a-4382-a6e9-00a032ba5a34")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Value" "INT"
			(at 1.913174 0 0)
			(layer "F.SilkS" knockout)
			(uuid "bed7eb81-f404-4446-a1d6-1b66ac2fea6c")
			(effects
				(font
					(size 0.8 0.8)
					(thickness 0.16)
					(bold yes)
				)
			)
		)
		(property "Datasheet" "~"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "6f0f147f-2131-4538-8432-206d7398cb70")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Description" "test point"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "610ef0b2-623d-41bb-8285-3c295bc7725d")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(path "/af928721-79e0-4dbd-9302-cd57a57ce5a4/e2adfe66-2913-41b9-a1c3-824c8ef279a4")
		(attr smd exclude_from_pos_files exclude_from_bom)
		(duplicate_pad_numbers_are_jumpers no)
		(fp_circle
			(center 0 0)
			(end 0 0.7)
			(stroke
				(width 0.12)
				(type solid)
			)
			(fill no)
			(layer "F.SilkS")
			(uuid "c4d44827-5c3d-4ac1-98bb-3099cc41676a")
		)
		(fp_circle
			(center 0 0)
			(end 1 0)
			(stroke
				(width 0.05)
				(type solid)
			)
			(fill no)
			(layer "F.CrtYd")
			(uuid "bbf6b282-c672-4c11-b1e6-03f605ab53f7")
		)
		(fp_text user "${REFERENCE}"
			(at 0 -1.45 0)
			(layer "F.Fab")
			(uuid "60bfa352-6543-41b2-aed2-355dc422e765")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(pad "1" smd circle
			(at 0 0)
			(size 1 1)
			(layers "F.Cu" "F.Mask")
			(net "/MCU/~{ChargingChipInterrupt}")
			(uuid "bc2ca45c-fb69-4297-8949-435022b73a18")
		)
		(embedded_fonts no)
	)
	(footprint "TestPoint:TestPoint_Pad_D1.0mm"
		(layer "F.Cu")
		(uuid "a54e11f7-14e1-4b7f-9f56-2842c12c99e0")
		(at 213 29)
		(descr "SMD pad as test Point, diameter 1.0mm")
		(tags "test point SMD pad")
		(property "Reference" "TP2"
			(at 0 -1.448 0)
			(layer "F.SilkS")
			(hide yes)
			(uuid "3766a287-1619-4617-9bb5-28e34dae6ca1")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Value" "D-"
			(at 1.894127 0 0)
			(layer "F.SilkS" knockout)
			(uuid "e56307e0-d7a9-4dc4-9add-82c63e2dc33b")
			(effects
				(font
					(size 0.8 0.8)
					(thickness 0.16)
					(bold yes)
				)
			)
		)
		(property "Datasheet" "~"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "36a5bb94-b568-42b2-aae9-8797973b7669")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Description" "test point"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "c182d126-5188-4438-97b7-fa0df629e319")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(path "/a24a3d75-e466-4feb-b98a-50e4b7a182a1/cf69148e-1622-4acc-8724-97cec9c9f829")
		(attr smd exclude_from_pos_files exclude_from_bom)
		(duplicate_pad_numbers_are_jumpers no)
		(fp_circle
			(center 0 0)
			(end 0 0.7)
			(stroke
				(width 0.12)
				(type solid)
			)
			(fill no)
			(layer "F.SilkS")
			(uuid "444ae43f-645c-4a04-9b4e-2aa9d9f74d9d")
		)
		(fp_circle
			(center 0 0)
			(end 1 0)
			(stroke
				(width 0.05)
				(type solid)
			)
			(fill no)
			(layer "F.CrtYd")
			(uuid "c9f1f4d8-f1f2-4b3d-a533-04e2dc3c880e")
		)
		(fp_text user "${REFERENCE}"
			(at 0 -1.45 0)
			(layer "F.Fab")
			(uuid "fb432dce-face-4e94-9196-3f606c8e07ec")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(pad "1" smd circle
			(at 0 0)
			(size 1 1)
			(layers "F.Cu" "F.Mask")
			(net "/MCU/USB.D-")
			(uuid "ea9b4481-cdf3-489f-985a-9334822327b2")
		)
		(embedded_fonts no)
	)
	(footprint "TestPoint:TestPoint_Pad_D1.0mm"
		(layer "F.Cu")
		(uuid "bd91dd22-1b21-4626-8383-6dac8037577d")
		(at 210 31)
		(descr "SMD pad as test Point, diameter 1.0mm")
		(tags "test point SMD pad")
		(property "Reference" "TP11"
			(at 0 -1.448 0)
			(layer "F.SilkS")
			(hide yes)
			(uuid "ba3c4c2d-f661-4b94-b571-97065101d059")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Value" "VBUS"
			(at 0 1.587688 0)
			(layer "F.SilkS" knockout)
			(uuid "0c13b9ee-b832-4ff2-92bc-384f0aee014e")
			(effects
				(font
					(size 0.8 0.8)
					(thickness 0.16)
					(bold yes)
				)
			)
		)
		(property "Datasheet" "~"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "57396075-4d79-42b1-9327-fad392f0a3f5")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Description" "test point"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "0ff20797-18b4-4f13-ac50-592054cf5951")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(path "/a24a3d75-e466-4feb-b98a-50e4b7a182a1/dee8e6a8-27c2-43ec-80dc-afad2ecbcd72")
		(attr smd exclude_from_pos_files exclude_from_bom)
		(duplicate_pad_numbers_are_jumpers no)
		(fp_circle
			(center 0 0)
			(end 0 0.7)
			(stroke
				(width 0.12)
				(type solid)
			)
			(fill no)
			(layer "F.SilkS")
			(uuid "ac8ab727-f5c9-45cc-b1ab-d80dcb704d66")
		)
		(fp_circle
			(center 0 0)
			(end 1 0)
			(stroke
				(width 0.05)
				(type solid)
			)
			(fill no)
			(layer "F.CrtYd")
			(uuid "181525a5-dd3c-4f95-a7b6-4fa5b7e248e1")
		)
		(fp_text user "${REFERENCE}"
			(at 0 -1.45 0)
			(layer "F.Fab")
			(uuid "bc40e9ac-af9d-4aa0-b8d6-da676fbe6bff")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(pad "1" smd circle
			(at 0 0)
			(size 1 1)
			(layers "F.Cu" "F.Mask")
			(net "V_BUS")
			(uuid "4744f813-ad34-4267-871e-6cd0a48112e8")
		)
		(embedded_fonts no)
	)
	(footprint "TestPoint:TestPoint_Pad_D1.0mm"
		(layer "F.Cu")
		(uuid "d277dcad-9123-4215-b4ce-8522c6cb8932")
		(at 212.5 44)
		(descr "SMD pad as test Point, diameter 1.0mm")
		(tags "test point SMD pad")
		(property "Reference" "TP1"
			(at 0 -1.448 0)
			(layer "F.SilkS")
			(hide yes)
			(uuid "d4ffb54a-d092-4f58-a2d1-274e32b489ce")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Value" "D+"
			(at 1.894127 0 0)
			(layer "F.SilkS" knockout)
			(uuid "0cfafb1a-9373-4300-9076-3563c3087f1b")
			(effects
				(font
					(size 0.8 0.8)
					(thickness 0.16)
					(bold yes)
				)
			)
		)
		(property "Datasheet" "~"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "ce223606-95ea-4cfb-a511-a0af7d1d56e8")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Description" "test point"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "6fd56168-73dd-4f05-bc69-0a57eaebe92b")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(path "/a24a3d75-e466-4feb-b98a-50e4b7a182a1/96eb632d-bdc1-4ce7-a59b-8489904edcb4")
		(attr smd exclude_from_pos_files exclude_from_bom)
		(duplicate_pad_numbers_are_jumpers no)
		(fp_circle
			(center 0 0)
			(end 0 0.7)
			(stroke
				(width 0.12)
				(type solid)
			)
			(fill no)
			(layer "F.SilkS")
			(uuid "c645cb9c-346b-431f-a434-169307acd07d")
		)
		(fp_circle
			(center 0 0)
			(end 1 0)
			(stroke
				(width 0.05)
				(type solid)
			)
			(fill no)
			(layer "F.CrtYd")
			(uuid "36c16e05-86c2-45c2-b33d-76d2152b7239")
		)
		(fp_text user "${REFERENCE}"
			(at 0 -1.45 0)
			(layer "F.Fab")
			(uuid "2026887d-179e-4c8e-8581-c9ef108c421d")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(pad "1" smd circle
			(at 0 0)
			(size 1 1)
			(layers "F.Cu" "F.Mask")
			(net "/MCU/USB.D+")
			(uuid "c4a05b27-381b-4530-84e3-396f312ab598")
		)
		(embedded_fonts no)
	)
	(footprint "TestPoint:TestPoint_Pad_D1.0mm"
		(layer "F.Cu")
		(uuid "e11a8ffc-f901-4db6-8f78-1816d648d98f")
		(at 156.5 18.5)
		(descr "SMD pad as test Point, diameter 1.0mm")
		(tags "test point SMD pad")
		(property "Reference" "TP14"
			(at 0 -1.448 0)
			(layer "F.SilkS")
			(hide yes)
			(uuid "74ba15ad-06f2-426c-a0d5-98effa6acff1")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Value" "INT1"
			(at 2.294127 0 0)
			(layer "F.SilkS" knockout)
			(uuid "dd851513-a825-4c25-ba82-4a1fb3078979")
			(effects
				(font
					(size 0.8 0.8)
					(thickness 0.16)
					(bold yes)
				)
			)
		)
		(property "Datasheet" "~"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "87fd6095-1936-4ce0-98cd-78b524ce3627")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Description" "test point"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "386d0335-7d92-434b-9903-0b0d72ac0627")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(path "/db75d338-3a03-4feb-a76e-be79011cbec0/bf173bb6-d960-4de6-946a-48b787b420e3")
		(attr smd exclude_from_pos_files exclude_from_bom)
		(duplicate_pad_numbers_are_jumpers no)
		(fp_circle
			(center 0 0)
			(end 0 0.7)
			(stroke
				(width 0.12)
				(type solid)
			)
			(fill no)
			(layer "F.SilkS")
			(uuid "438d8ec8-4cc9-4c38-9718-698819880d36")
		)
		(fp_circle
			(center 0 0)
			(end 1 0)
			(stroke
				(width 0.05)
				(type solid)
			)
			(fill no)
			(layer "F.CrtYd")
			(uuid "2890e0ee-3036-4fdb-9bd6-57c9d5fd047c")
		)
		(fp_text user "${REFERENCE}"
			(at 0 -1.45 0)
			(layer "F.Fab")
			(uuid "2932726d-85bd-478c-ab9d-c0a8bad28c92")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(pad "1" smd circle
			(at 0 0)
			(size 1 1)
			(layers "F.Cu" "F.Mask")
			(net "/LED Matricies/~{Chip1Interrupt}")
			(uuid "bfa4b609-5080-43b5-b008-f88bb1da600e")
		)
		(embedded_fonts no)
	)
	(footprint "TestPoint:TestPoint_Pad_D1.0mm"
		(layer "F.Cu")
		(uuid "e26b876d-d652-4c24-94ff-8bc0eb4bb0ad")
		(at 225 27)
		(descr "SMD pad as test Point, diameter 1.0mm")
		(tags "test point SMD pad")
		(property "Reference" "TP13"
			(at 0 -1.448 0)
			(layer "F.SilkS")
			(hide yes)
			(uuid "94cc9ee8-b9f9-4a41-b0c8-bcd03bd06a5a")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Value" "VREG"
			(at -2.503651 0 0)
			(layer "F.SilkS" knockout)
			(uuid "84546158-9b1f-4c3a-8292-53adbb75a51f")
			(effects
				(font
					(size 0.8 0.8)
					(thickness 0.16)
					(bold yes)
				)
			)
		)
		(property "Datasheet" "~"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "c038bc3e-85af-490d-8c00-732e6769a97a")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Description" "test point"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "c17d7bd7-f020-4fdd-ba51-6d56d95aea32")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(path "/af928721-79e0-4dbd-9302-cd57a57ce5a4/0269f772-cab4-4c9f-8557-5dfa43c1279c")
		(attr smd exclude_from_pos_files exclude_from_bom)
		(duplicate_pad_numbers_are_jumpers no)
		(fp_circle
			(center 0 0)
			(end 0 0.7)
			(stroke
				(width 0.12)
				(type solid)
			)
			(fill no)
			(layer "F.SilkS")
			(uuid "e4467873-9f1f-4192-a7f5-4c5bea738420")
		)
		(fp_circle
			(center 0 0)
			(end 1 0)
			(stroke
				(width 0.05)
				(type solid)
			)
			(fill no)
			(layer "F.CrtYd")
			(uuid "7b63bb39-88b3-48ba-a752-1428609f5e6b")
		)
		(fp_text user "${REFERENCE}"
			(at 0 -1.45 0)
			(layer "F.Fab")
			(uuid "681ed143-51ba-42f0-851b-81f2ab552020")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(pad "1" smd circle
			(at 0 0)
			(size 1 1)
			(layers "F.Cu" "F.Mask")
			(net "V_REG0")
			(uuid "eed0bd9b-b4d9-418a-92c4-f1b47bc03ed9")
		)
		(embedded_fonts no)
	)
	(footprint "TestPoint:TestPoint_Pad_D1.0mm"
		(layer "F.Cu")
		(uuid "e462947c-1d8e-4f5c-9632-73b173c12164")
		(at 173 53.5)
		(descr "SMD pad as test Point, diameter 1.0mm")
		(tags "test point SMD pad")
		(property "Reference" "TP7"
			(at 0 -1.448 0)
			(layer "F.SilkS")
			(hide yes)
			(uuid "2f438aa5-220c-4320-a134-79dfc9761bdc")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Value" "VIN"
			(at -1.95127 0 0)
			(layer "F.SilkS" knockout)
			(uuid "c9f0e81c-3b5d-4ceb-a7d7-2e8e81cc6bd8")
			(effects
				(font
					(size 0.8 0.8)
					(thickness 0.16)
					(bold yes)
				)
			)
		)
		(property "Datasheet" "~"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "c9bcfa46-b90a-432b-827f-23090788bbc6")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Description" "test point"
			(at 0 0 0)
			(unlocked yes)
			(layer "F.Fab")
			(hide yes)
			(uuid "8aa9f496-6b54-442b-9f46-8cc05ddfcf61")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(path "/a24a3d75-e466-4feb-b98a-50e4b7a182a1/cf157e93-d380-461f-8261-943abfe74070")
		(attr smd exclude_from_pos_files exclude_from_bom)
		(duplicate_pad_numbers_are_jumpers no)
		(fp_circle
			(center 0 0)
			(end 0 0.7)
			(stroke
				(width 0.12)
				(type solid)
			)
			(fill no)
			(layer "F.SilkS")
			(uuid "2f6b0fba-d563-42f7-98df-0cfef8e1db5d")
		)
		(fp_circle
			(center 0 0)
			(end 1 0)
			(stroke
				(width 0.05)
				(type solid)
			)
			(fill no)
			(layer "F.CrtYd")
			(uuid "bd43130c-e4c9-49a5-9935-77a298858d01")
		)
		(fp_text user "${REFERENCE}"
			(at 0 -1.45 0)
			(layer "F.Fab")
			(uuid "dfa8f678-d86f-4162-805e-97238be0cac3")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(pad "1" smd circle
			(at 0 0)
			(size 1 1)
			(layers "F.Cu" "F.Mask")
			(net "V_IN_TPS")
			(uuid "2dd047ed-241b-4d6a-9c42-84328d00963d")
		)
		(embedded_fonts no)
	)
"""

s = BOARD.read_text()
assert '"TestPoint:TestPoint_Pad_D1.0mm"' not in s, "test pads are already on this board"
s = s.rstrip()
assert s.endswith(")")
BOARD.write_text(s[:-1] + PADS + ")\n")
print({"test pads": PADS.count('(footprint "TestPoint:')})
