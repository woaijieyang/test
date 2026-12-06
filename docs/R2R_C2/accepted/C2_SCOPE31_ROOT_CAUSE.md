# C2全类职责与31条导航失败来源核验

本次只读核查31条锁定数据的77个已有轨迹版本，没有新分割、导航或规则修改。不是重新扫描、重新归属全部原始语料。

## 结论

- 77/77个版本的登记navmesh起点—目标连通。未发现几何不可达；这不证明Actor一定能理解或完成指令。
- NE、SR、Oracle-SR逐版本复现；SPL、nDTW沿用已审计值，没有在本次重算。
- encounter_v1的26条失败中：17条从未进入3m范围；8条进入后离开并在范围外STOP；997进入后运行到500步。
- 上述行为不是分割缺陷标签。没有源文／文本约束缺失证据时，不能通过加back禁令、前缀或修改规则强行解释。
- 两份后加的A6提示仍均未通过成功保护；当前无可采用的新增广泛衔接规则。已确认24身份过约束的既有修正不被推倒，第一类107条和其他已接受规则不动。

## 模块定位

- **generator/dataset_rules/r2r_event_identity.md:8 (both rejected private variants)**：C2 identity supplement duplicates general cut/entry workflow and can influence command phrasing and grouping. observed collateral output changes; no unique per-sentence causal attribution。
- **generator/dataset_rules/r2r_en.md:G-P1-B/G-P2-B2**：Existing workflow already owns cut selection and minimal sufficient inherited entry. Broadly restating it in A6 did not produce stable preservation. verified exact source responsibilities, not a new semantic defect。
- **Reviewer G-P2 equivalents and exact actual request155**：Same visible R0 messages/schema/model/effort produced pass vs revise; finalG1 stayed successful. confirmed judgment variability; not evidence that all review repair is harmful。
- **Host assembly / original Actor task input**：Actual complete assigned English matches approved assembly; no missing text or quote loss detected in these runs. verified task-local engineering chain。
- **Original Actor execution / recorded navmesh**：All31 selected starts and goals geometrically connected; nine v1 failures visited radius but failed termination. Geometry does not prove language comprehension or Actor success capability. verified geometry and actions; model code remains unmodified。

## 完整31条观察结果

| ID | SR | 起点→目标测地距离m | 最小NE/步 | 首次进入3m | 最终NE m | 步数 | 观察结果 |
|---|---:|---:|---|---|---:|---:|---|
| 5 | 0 | 9.661 | 5.265/31 | 从未 | 7.664 | 65 | STOP_without_radius_visit |
| 32 | 0 | 6.362 | 1.818/76 | 22 | 3.458 | 88 | radius_visit_then_STOP_outside |
| 48 | 1 | 10.053 | 0.744/62 | 52 | 0.744 | 63 | success |
| 108 | 0 | 7.423 | 5.283/61 | 从未 | 7.012 | 73 | STOP_without_radius_visit |
| 140 | 1 | 13.368 | 0.303/272 | 259 | 1.874 | 280 | success |
| 160 | 0 | 9.721 | 4.806/61 | 从未 | 5.034 | 78 | STOP_without_radius_visit |
| 176 | 1 | 6.970 | 0.516/119 | 104 | 0.516 | 120 | success |
| 180 | 0 | 7.953 | 3.045/39 | 从未 | 8.016 | 65 | STOP_without_radius_visit |
| 200 | 0 | 5.942 | 5.786/19 | 从未 | 7.105 | 107 | STOP_without_radius_visit |
| 381 | 1 | 12.643 | 0.306/260 | 248 | 2.128 | 271 | success |
| 403 | 1 | 8.812 | 1.316/46 | 32 | 1.391 | 49 | success |
| 832 | 0 | 9.908 | 9.246/31 | 从未 | 10.118 | 64 | STOP_without_radius_visit |
| 890 | 0 | 14.540 | 4.659/99 | 从未 | 5.209 | 104 | STOP_without_radius_visit |
| 891 | 0 | 14.540 | 3.543/55 | 从未 | 8.050 | 109 | STOP_without_radius_visit |
| 920 | 0 | 9.114 | 8.234/60 | 从未 | 19.039 | 346 | STOP_without_radius_visit |
| 955 | 0 | 8.735 | 4.548/124 | 从未 | 4.548 | 125 | STOP_without_radius_visit |
| 997 | 0 | 6.506 | 0.205/118 | 31 | 5.992 | 500 | radius_visit_then_budget |
| 1046 | 0 | 8.727 | 0.213/101 | 90 | 3.492 | 201 | radius_visit_then_STOP_outside |
| 1047 | 0 | 8.727 | 3.183/117 | 从未 | 3.244 | 119 | STOP_without_radius_visit |
| 1058 | 0 | 11.287 | 11.287/0 | 从未 | 20.537 | 38 | STOP_without_radius_visit |
| 1087 | 0 | 5.602 | 0.152/30 | 17 | 3.850 | 47 | radius_visit_then_STOP_outside |
| 1089 | 0 | 5.602 | 0.222/28 | 17 | 3.410 | 43 | radius_visit_then_STOP_outside |
| 1092 | 0 | 4.975 | 2.365/23 | 18 | 3.357 | 38 | radius_visit_then_STOP_outside |
| 1104 | 0 | 13.415 | 0.141/80 | 68 | 12.142 | 130 | radius_visit_then_STOP_outside |
| 1162 | 0 | 10.697 | 0.047/80 | 68 | 9.970 | 121 | radius_visit_then_STOP_outside |
| 1292 | 0 | 8.644 | 5.229/55 | 从未 | 7.746 | 304 | STOP_without_radius_visit |
| 1433 | 0 | 9.276 | 5.707/77 | 从未 | 5.707 | 78 | STOP_without_radius_visit |
| 1496 | 0 | 14.938 | 14.938/0 | 从未 | 21.456 | 347 | STOP_without_radius_visit |
| 1559 | 0 | 5.029 | 5.029/0 | 从未 | 12.211 | 38 | STOP_without_radius_visit |
| 1651 | 0 | 11.789 | 0.171/59 | 48 | 6.030 | 98 | radius_visit_then_STOP_outside |
| 1756 | 0 | 13.441 | 6.834/74 | 从未 | 6.834 | 75 | STOP_without_radius_visit |

## 进入指标范围后仍失败的9条

3m只是评测范围，不能写入Actor指令，也不是目标地标的检测信号。坐标来自实际记录；模型对房间和完成状态的描述仅为其自述。

### Episode 32

原文：
Go through the single door on the right.Turn left and go through the door on the left.  Stand by the bottom right side of the massage table. 

实际最终输入：
```text
Go through the single door on the right.
After going through the single door on the right, turn left and go through the door on the left. Stand by the bottom right side of the massage table. 
```
- first_radius_visit: step 22, NE 2.967791m，位置 [-6.123051166534424, 1.0461080074310303, -1.614579677581787]。
```text
frame 20 / call 9: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- closest_recorded_pose: step 76, NE 1.817557m，位置 [-4.849112510681152, 1.0461080074310303, -0.8892534971237183]。
```text
frame 75 / call 33: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- last_radius_visit: step 85, NE 2.960710m，位置 [-6.248050689697266, 1.0461080074310303, -1.0089906454086304]。
```text
frame 85 / call 39: <BEGIN_OF_ACTION> The next action is move forward 50 cm.
```
- exit_after_last_visit: step 86, NE 3.209417m，位置 [-6.489531993865967, 1.0461080074310303, -0.9442858695983887]。
```text
frame 85 / call 39: <BEGIN_OF_ACTION> The next action is move forward 50 cm.
```
- terminal: step 88, NE 3.458484m，位置 [-6.731013298034668, 1.0461080074310303, -0.879581093788147]。
```text
frame 87 / call 40: <BEGIN_OF_ACTION> I think I should stop because I have finished the instruction.
```
原始轨迹：`/data/zy/vln/case1/outputs/subtaskAdapter/v664-p2-targeted-20261127/navigation-C2EO11-gpu47-shared/v664-p2-C2EO11-candidate-20261206-r0/navigation-batch001/runs/D-r2r-001/trace/episodes/8bd15895fb90ac37981055ed4a016d59f888e249b53e669a3aa127f2801e9c01/trace.jsonl`；SHA256 `82f1fdc890071bbeaf8e28b30c9ab2e639282621ce4c2f9ffdd69808b967dee0`。

### Episode 997

原文：
With the table to your left, go through the door on the right and down the stairs.  On the landing, go outside through the door rather than going down more stairs.  Stop in the doorway going outside. 

实际最终输入：
```text
With the table to your left, go through the door on the right and down the stairs to the landing.
On the landing, go outside through the door rather than going down more stairs.  Stop in the doorway going outside. 
```
- first_radius_visit: step 31, NE 2.936040m，位置 [-0.2311994433403015, 0.025982454419136047, 0.4138113260269165]。
```text
frame 30 / call 13: <BEGIN_OF_ACTION> The next action is move forward 50 cm.
```
- closest_recorded_pose: step 118, NE 0.204824m，位置 [-3.297150135040283, -0.6094922423362732, 0.5164192914962769]。
```text
frame 117 / call 48: <BEGIN_OF_ACTION> The next action is move forward 50 cm.
```
- last_radius_visit: step 131, NE 2.783738m，位置 [-1.1532011032104492, -1.8900034427642822, -0.5668691396713257]。
```text
frame 129 / call 58: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- exit_after_last_visit: step 132, NE 3.150184m，位置 [-0.9007598161697388, -2.126333475112915, -0.6151341795921326]。
```text
frame 132 / call 59: <BEGIN_OF_ACTION> The next action is turn right 15 degree.
```
- terminal: step 500, NE 5.992167m，位置 [1.9537353515625, -2.290003538131714, 0.6602925062179565]。
```text
frame 497 / call 239: <BEGIN_OF_ACTION> The next action is turn right 45 degree.
```
原始轨迹：`/data/zy/vln/case1/outputs/subtaskAdapter/v664-r2r-formal-20261126-r0/navigation-gpu567/navigation-batch179/runs/D-r2r-179/trace/episodes/73f88de1670e35e594feadef7a6d532caaf95db6da72c0a7b2f5e886f6264edc/trace.jsonl`；SHA256 `692b39c65a087b94eecc93c15ef8297a5be2540a2b98a66a279ba69b1e98ed38`。

### Episode 1046

原文：
walk between the columns towards the sofa. walk through the doorway with the white door. walk down the stairs. stop in front of the door leading outside. 

实际最终输入：
```text
Walk between the columns towards the sofa. Walk through the doorway with the white door.
Walk down the stairs. Stop in front of the door leading outside. 
```
- first_radius_visit: step 90, NE 2.840154m，位置 [-0.33620011806488037, 0.05237217992544174, 0.7508072853088379]。
```text
frame 89 / call 41: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- closest_recorded_pose: step 101, NE 0.213444m，位置 [-3.08620023727417, -0.6331354379653931, 0.7508072853088379]。
```text
frame 101 / call 45: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- last_radius_visit: step 198, NE 2.993374m，位置 [-0.9664903879165649, -2.0577492713928223, -0.406649649143219]。
```text
frame 197 / call 83: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- exit_after_last_visit: step 199, NE 3.279872m，位置 [-0.7164903879165649, -2.2164864540100098, -0.4066496193408966]。
```text
frame 197 / call 83: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- terminal: step 201, NE 3.492277m，位置 [-0.46649035811424255, -2.2582504749298096, -0.4066495895385742]。
```text
frame 200 / call 84: <BEGIN_OF_ACTION> I think I should stop because I have finished the instruction.
```
原始轨迹：`/data/zy/vln/case1/outputs/subtaskAdapter/v664-r2r-formal-20261126-r0/navigation-gpu567/navigation-batch173/runs/D-r2r-173/trace/episodes/88c450254a75fd2f69449fd28bc75d76eae6d3fa653de82f282688f81014a6aa/trace.jsonl`；SHA256 `7c473bad686297f0caa022410cd4a9502335cf85cde7dc0e45b5fb638c903008`。

### Episode 1087

原文：
Face the indoor grill and turn right. Walk straight through the door way.  Walk passed the microwave on the left. Walk through the doorway and stop beside the door. 

实际最终输入：
```text
Face the indoor grill and turn right. Walk straight through the doorway.
After walking straight through the doorway, walk past the microwave on the left. Walk through the doorway and stop beside the door. 
```
- first_radius_visit: step 17, NE 2.854912m，位置 [-2.7698497772216797, 0.12711000442504883, -0.846045970916748]。
```text
frame 15 / call 6: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- closest_recorded_pose: step 30, NE 0.152004m，位置 [0.21311315894126892, 0.12711000442504883, -0.9754554033279419]。
```text
frame 30 / call 12: <BEGIN_OF_ACTION> The next action is turn right 15 degree.
```
- last_radius_visit: step 42, NE 2.849911m，位置 [2.9212801456451416, 0.12711000442504883, -0.9093784093856812]。
```text
frame 40 / call 16: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- exit_after_last_visit: step 43, NE 3.099911m，位置 [3.1712801456451416, 0.12711000442504883, -0.9093782901763916]。
```text
frame 43 / call 17: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- terminal: step 47, NE 3.849911m，位置 [3.9212801456451416, 0.12711000442504883, -0.909377932548523]。
```text
frame 46 / call 18: <BEGIN_OF_ACTION> I think I should stop because I have finished the instruction.
```
原始轨迹：`/data/zy/vln/case1/outputs/subtaskAdapter/v664-p2-targeted-20261127/navigation-C2EO11-gpu47-shared/v664-p2-C2EO11-candidate-20261206-r0/navigation-batch007/runs/D-r2r-007/trace/episodes/047d57d370b09ff9bebab9af42c869e32af53a8a4fcec38a03a893ac916441ec/trace.jsonl`；SHA256 `64f4d14d8223a25dd469c8fc75f66221681694fec3118a866ddd565e01ba2c54`。

### Episode 1089

原文：
With the grill/oven on your left, walk straight through to the room with the microwaves.  Walk straight through this room and out the door on the other side.  Stop after stepping through the door at the end. 

实际最终输入：
```text
With the grill/oven on your left, walk straight through to the room with the microwaves.
Walk straight through this room and out the door on the other side.  Stop after stepping through the door at the end. 
```
- first_radius_visit: step 17, NE 2.854912m，位置 [-2.7698497772216797, 0.12711000442504883, -0.846045970916748]。
```text
frame 15 / call 6: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- closest_recorded_pose: step 28, NE 0.222019m，位置 [-0.019849777221679688, 0.12711000442504883, -0.846045970916748]。
```text
frame 27 / call 10: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- last_radius_visit: step 40, NE 2.910089m，位置 [2.9801502227783203, 0.12711000442504883, -0.846045970916748]。
```text
frame 39 / call 14: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- exit_after_last_visit: step 41, NE 3.159906m，位置 [3.2301502227783203, 0.12711000442504883, -0.846045970916748]。
```text
frame 39 / call 14: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- terminal: step 43, NE 3.409768m，位置 [3.4801502227783203, 0.12711000442504883, -0.846045970916748]。
```text
frame 42 / call 15: <BEGIN_OF_ACTION> I think I should stop because I have finished the instruction.
```
原始轨迹：`/data/zy/vln/case1/outputs/subtaskAdapter/v664-r2r-formal-20261126-r0/navigation-gpu567/navigation-batch001/runs/D-r2r-001/trace/episodes/1157ce194d6473b77a68e76c1ab9acd6c8fdc2442bb07782337823a734e46d6d/trace.jsonl`；SHA256 `56e50ffa529a4aab0dd6f39207b5aa57fbd5ac1aba9884e1394c2c85df628b92`。

### Episode 1092

原文：
Turn to face black door. Walk forward. Turn right to walk past stairs. Stop in front of door on right. 

实际最终输入：
```text
Turn to face the black door. Walk forward. Turn right to walk past the stairs. Stop in front of the door on the right. 
```
- first_radius_visit: step 18, NE 2.931947m，位置 [-2.0836760997772217, 0.5179558992385864, 6.078815937042236]。
```text
frame 16 / call 7: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- closest_recorded_pose: step 23, NE 2.364775m，位置 [-2.0836760997772217, 0.46425914764404297, 4.828815937042236]。
```text
frame 22 / call 9: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- last_radius_visit: step 29, NE 2.922019m，位置 [-2.0836760997772217, 0.46425914764404297, 3.3288159370422363]。
```text
frame 28 / call 11: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- exit_after_last_visit: step 30, NE 3.133656m，位置 [-2.0836760997772217, 0.46425914764404297, 3.0788159370422363]。
```text
frame 28 / call 11: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- terminal: step 38, NE 3.356632m，位置 [-2.0836760997772217, 0.46425914764404297, 2.8288159370422363]。
```text
frame 37 / call 14: <BEGIN_OF_ACTION> I think I should stop because I have finished the instruction.
```
原始轨迹：`/data/zy/vln/case1/outputs/subtaskAdapter/v664-p2-targeted-20261127/navigation-C2ER10-gpu47-shared/v664-p2-C2ER10-candidate-20261206-r0/navigation-batch004/runs/D-r2r-004/trace/episodes/a31632996940620ad34fdff4e578319888490295a76e921cf219391777efefa7/trace.jsonl`；SHA256 `b03a49579bd363ea46d47e88b9cc0a2fea7f2dfa98744f612f15dc32b163e077`。

### Episode 1104

原文：
Turn around and go through the door. Turn right and continue down the red carpet. Stop at the end of the hall and the door. 

实际最终输入：
```text
Turn around and go through the door. Turn right and continue down the red carpet. Stop at the end of the hall and the door. 
```
- first_radius_visit: step 68, NE 2.846890m，位置 [15.79300308227539, 0.00952601432800293, -0.29741621017456055]。
```text
frame 68 / call 25: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- closest_recorded_pose: step 80, NE 0.141391m，位置 [18.51744842529297, 0.12318598479032516, -0.10330155491828918]。
```text
frame 78 / call 30: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- last_radius_visit: step 92, NE 2.891256m，位置 [21.51744842529297, 0.12505099177360535, -0.10330119729042053]。
```text
frame 90 / call 34: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- exit_after_last_visit: step 93, NE 3.142715m，位置 [21.76744842529297, 0.07935118675231934, -0.10330116748809814]。
```text
frame 93 / call 35: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- terminal: step 130, NE 12.141615m，位置 [30.76744842529297, 0.00952601432800293, -0.10330009460449219]。
```text
frame 129 / call 47: <BEGIN_OF_ACTION> I think I should stop because I have finished the instruction.
```
原始轨迹：`/data/zy/vln/case1/outputs/subtaskAdapter/v664-p2-targeted-20261127/navigation-C2ER10-gpu47-shared/v664-p2-C2ER10-candidate-20261206-r0/navigation-batch005/runs/D-r2r-005/trace/episodes/34891e05795db1e6da1ccff59cc65f8f8bb755b7fab7c54883c3a76172a0e330/trace.jsonl`；SHA256 `826bbec9c39ea61e35258ec60799cefea0890900bf9758899b54194bcd24ca05`。

### Episode 1162

原文：
Walk all the way forward towards the door, and turn left. Walk forward, and stop at the other door. 

实际最终输入：
```text
Walk all the way forward towards the door, and turn left.
Walk forward, and stop at the other door. 
```
- first_radius_visit: step 68, NE 2.765355m，位置 [27.512601852416992, 0.3011360168457031, -13.979879379272461]。
```text
frame 67 / call 28: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- closest_recorded_pose: step 80, NE 0.047065m，位置 [24.788156509399414, 0.20952606201171875, -13.785764694213867]。
```text
frame 78 / call 33: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- last_radius_visit: step 92, NE 2.970467m，位置 [21.788156509399414, 0.20952606201171875, -13.785764694213867]。
```text
frame 90 / call 37: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- exit_after_last_visit: step 93, NE 3.220450m，位置 [21.538156509399414, 0.20952606201171875, -13.785764694213867]。
```text
frame 93 / call 38: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- terminal: step 121, NE 9.970310m，位置 [14.788156509399414, 0.20952606201171875, -13.785764694213867]。
```text
frame 120 / call 47: <BEGIN_OF_ACTION> I think I should stop because I have finished the instruction.
```
原始轨迹：`/data/zy/vln/case1/outputs/subtaskAdapter/v664-r2r-formal-20261126-r0/navigation-gpu567/navigation-batch026/runs/D-r2r-026/trace/episodes/a2f4c95200aa25b1f2f3f9d8db63a53e1d6e6e99dedec01f08f7b437135915f0/trace.jsonl`；SHA256 `374652755dcc83a7598dfc4d8860a03feefd0283575ff2c96622a603a6cdb8d3`。

### Episode 1651

原文：
Go into the doorway to the right of the big painting, go straight down the hallway into the double doorway and stop. 

实际最终输入：
```text
Go into the doorway to the right of the big painting.
From that doorway, go straight down the hallway into the double doorway and stop. 
```
- first_radius_visit: step 48, NE 2.868239m，位置 [29.025251388549805, 0.02422231435775757, -8.402127265930176]。
```text
frame 48 / call 20: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- closest_recorded_pose: step 59, NE 0.171336m，位置 [29.025251388549805, 0.10343243181705475, -11.152127265930176]。
```text
frame 57 / call 23: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- last_radius_visit: step 81, NE 2.992318m，位置 [27.775251388549805, 0.10208200663328171, -13.902127265930176]。
```text
frame 79 / call 31: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- exit_after_last_visit: step 82, NE 3.188077m，位置 [27.525251388549805, 0.32716917991638184, -13.902127265930176]。
```text
frame 82 / call 32: <BEGIN_OF_ACTION> The next action is move forward 75 cm.
```
- terminal: step 98, NE 6.029989m，位置 [23.775251388549805, 0.20952606201171875, -13.902127265930176]。
```text
frame 97 / call 37: <BEGIN_OF_ACTION> I think I should stop because I have finished the instruction.
```
原始轨迹：`/data/zy/vln/case1/outputs/subtaskAdapter/v664-p2-targeted-20261127/navigation-C2ER10-gpu47-shared/v664-p2-C2ER10-candidate-20261206-r0/navigation-batch008/runs/D-r2r-008/trace/episodes/542009be2992319bcd9fb474eed90e309f434db5ff73e1174df727ab15f3062c/trace.jsonl`；SHA256 `8bc3dd0a59e7f69333d5d2e43e31c047efa6a1a3de5de5ae724dec06bda7e3d3`。

## 后续改动必须满足的证据要求

1. 明确原文要求、最终文本的具体差异及产生角色；元数据缺陷不能直接当Actor输入缺陷。
2. 分别证明规则的语义职责与作用范围；当前身份类别不继续新增通用切分、前缀或标点偏好。
3. 依实际轨迹判断表达影响，允许观察性结论；不把整条损失唯一分配给片段、不虚构GT房间或阶段切换。
4. 新效果数据继续排除其他已解决类型及历史恢复；它们只作保护。不得按Episode挑两版最好结果拼接。

完整几何距离序列及必要GT字段见 `C2_SCOPE31_GT_AUDIT.json`；完整模块定位、原文/最终输入、停止附近动作和模型输出关联见 `C2_SCOPE31_ROOT_CAUSE.json`。
