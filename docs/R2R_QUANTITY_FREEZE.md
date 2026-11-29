# 冻结说明：数量与序数专属规则 r2

当前冻结的是经过实测的源文适用范围、Generator计数角色规则、完整教学加载及已核验输入版本。不能将本说明理解为所有数量相关失败都已消失，或所有重新生成都会稳定无退化。

## 实测结果与适用范围

单一序数选择源文类型62条全部完成：原成功38/62→当前44/62，恢复209、229、264、521、1340、1527、1799共7条，原成功保留37/38；剩余退化277。SR提高9.677个百分点，平均SPL提高0.04955、NE降低0.56016米，nDTW略降0.00775。24条原失败恢复7条；历史baseline或v5成功的9条退化恢复6条，348、996、1464仍未恢复，不能归为模型绝对不可达。

40条类外原成功对照保留38/40，201、202发生重采样表达退化；107有未获唯一源文支持的门身份绑定，虽然本次导航仍成功。全部102条真实实验/核验输入汇总78/102→82/102，保留75/78原成功。所有失败、次级指标和语义风险均保留。

规则加载范围由原始英文决定，禁止按新SR决定是否应用。62条是当前具体源文形式，不等于674条词汇相关数据全有错误。场景/起点/终点代理与不同指令ID不能替代真正独立GT路径或未来场景泛化证明。

## 冻结的规则与责任

G-P2-A3-OT：将一个计数选择及其起点、对象类别、路径与最终位置作为完整目标组织；明确源文尽量保留，真实独立目标仍允许SPLIT。

G-P2-A3-OT-R：先区分计数事件角色。楼梯通行后的房间计数，须在英文选择附近保留源文动作完成的计数起点提示；源文已明确bottom/next-floor区域时保留，不虚构楼层、平台或朝向。计数经过条件不当作访问目标；一个最终目标且无中间停点/访问时，不把准备性退出或until-pass进度拆成新目标。

上述细化仅命中328、728、950、1237、1293、1641。950、1293的英文恢复必要完成提示，1641保留完整连续原文，G0首轮实现、R0一次pass、没有语义返修。6条原成功5/5保留，原失败1237仍失败。代码适用条件无Episode-ID、GT或性能值。

之前稳定增益的G-P2-A3-OS/R1和数量语言修复G-P2-A2-QR/R-P2-A2-QR保持原样，所有32条OS、4条QR及新增7条恢复的有效阶段提示词已逐字节核验。不能轻易改动这些块、适用条件和完整Dynamic教学。当前没有新增Reviewer拒绝标准；不要把合法但导航敏感的改写都称为Reviewer语义漏检。

## 数据流与证据边界

沿用真实CLI8个Generator与8个Reviewer容量、gpt-5.6-sol/high、任务独立干净配置及完整Dynamic，不修改本机全局技能/配置。每条保留Source→G0→R0→必要技术重试/返修→Renderer最终英文→Actor模型输入→动作/轨迹→独立指标。全部Subtask整体交给Actor，没有真实在线阶段切换。

125项R2R运行检查通过，完整1839×4阶段验证范围隔离；新Actor输入按空闲GPU4–7原生测评，同输入旧轨迹按完整任务键/英文/模型/解码/数据/导航网格核验复用。不同生成版本保留其真实源身份和UUID，未换绑回执；不能称102条均为新r2生成。

277的大小写/连接词/标点变化伴随导航退化，目前没有确认数量语义缺陷，不新增格式协议规则追逐单条。201、202未触发数量规则，其科学G0请求正文与旧版相同，属于尚未完全隔离的重新生成差异；不将整条损失归给某个词或本次数量规则。107的身份绑定由G0首次产生、R0沿用，Host未引入，物理身份真相仍未知；第二类按当前范围未修改。

## 使用与后续修改约束

只定点更新完整源文适用集，未命中任务保留原先验收过的输出。诊断控制样本的重新生成文本不覆盖未修改的正式输出；目标范围内277及所有失败仍保留，禁止按结果挑选目标。

源码、输入、记录和轨迹指纹见QOT_R2_FROZEN_REGISTRY.json、QOT_R2_FULL102_ANALYSIS.json和QOT_R2_FINAL_LOSS_ATTRIBUTION.json。本文对应已验证的代码规则；正式运行目录、实验记录与发布提交分别核验。发布状态以Git提交和独立发布回执为准，不把历史生成回执改绑到新提交。后续改动只动有证据的相关规则，必须保留已有恢复和原成功；不要改Actor、停止规则、评分或用模拟结果替代测评。


## 从原始发布版携带的已验证模块

本补丁基于33d66756发布版，除本次62条序数选择规则外，还携带已单独验证并冻结的序数台阶终点规则（32条，22/32→28/32，22条原成功全保留）及损坏数量表达保护（4条，2/4→2/4，无额外SR增益）。三组源文条件互不重叠，总目标98条按完整源文条件更新，不按候选SR筛选。它们的生成记录仍保留实际历史版本；全量指标合并须单独保留对应来源，不能声称98条均在同一次新生成中完成。


## Release integration verification

The measured source-only routing predicates are now in `host/r2r/quantity.py`.
`host/compile.py` calls that module only in its R2R branch; `host/run.py` records
its digest in the R2R prompt components. The existing parent-based integration
builder reconstructs both hooks exactly. No test, RxR pin, schema, Actor or
navigation evaluator was modified. All 1839 x 4 system-prompt hashes match the
measured r2 snapshot, including non-target instructions. Experimental receipts
retain their real historical source identities rather than being relabelled.

Baseline and release candidate each passed the full unfiltered 395-test suite
with zero failures, errors or skips using an experiment-local environment with
jsonschema 4.26.0. Initial missing historical objects were obtained from the
actual repository via a verified Git bundle; the external release-transaction
fixture ran at its original case-local directory depth. Failed setup logs are
retained in the experiment, not converted to successful tests.

The source-defined combined update set is OS32 + QR4 + OT62 = 98, with measured
success 62/98 -> 74/98, retaining 61/62 original successes. The other 1741 approved
inputs are unchanged. The resulting 1190 -> 1202 successful episodes in the
1839-input manifest is an exact-input result-reuse calculation, not a new full
1839-generation/navigation experiment. All target failures and loss 277 remain.
The 102-case diagnostic includes all 62 OT cases and 40 off-type success controls;
the diagnostic resampling losses 201/202 and semantic risk 107 remain documented.


## Terminal-motion ordinal-step coverage (OS-motion v0)

The same G-P2-A3-OS guidance now also reaches understandable terminal-motion
forms such as "Go up the first step" and "Step to the third step down and stop".
Only host/r2r/quantity.py changes runtime behavior. No guidance paragraph,
Reviewer criterion, schema, template, Actor or evaluator is changed. The source
predicate contains no episode IDs, GT, candidate scores or result lookup. Its
negative boundaries exclude before/between placements, later goals, independent
prior stops and conditional branches. All 98 previously accepted source cases
retain byte-identical four-phase system prompts; only nine additional Generator
sources change, verified over the full 1839 x 4 corpus.

All nine matching corpus records were covered: five original failures improve
0/5 -> 2/5 (241,1064); all four original successes remain 4/4. Twenty previously
undispatched off-type success controls retain 19/20, with loss 144 retained and
reviewed. The numeric gates were fixed before outputs. Five-case navigation is
four fresh runs plus one strict exact-input reuse; protection is fourteen fresh
plus ten strict reuses. All twelve new native jobs passed independent audits.
CLI produced 58 G0/R0 calls with zero technical or semantic repairs. Nonpreferred
but faithful splits remain reported: 241 recovered with two stages, while 1065
keeps the exact original failing Actor text. Do not claim all outputs follow
whole-source KEEP or that all remaining failures are numerical semantic errors.

For 144, unchanged scientific Generator input was resampled from "Then turn
left" to "Turn left". Stage order remains expressed. First model output differs
at frame44 under equal images/preprocessing/decoding/rest-prompt; first primitive
action differs at step69. The aligned after-poses remain different for the next
57 common steps. This is behavioral evidence, not an invented online stage
switch, landmark identification or attribution of the complete loss to Then.
Reviewer passed and Renderer preserved G0 English. This episode does not load
the new quantity gate, and no global connective/format rule is introduced for it.

Combined stair types cover 41 cases: 26/41 -> 34/41, retaining all 26 original
successes. Together with ordinal-object62 and quantitative-repair4, the fixed
source update set has 107 cases: 66/107 -> 80/107, retaining 65/66, with prior loss
277 still present. There are 15 recoveries and one loss. The other 1732 approved
inputs remain original. The resulting 1190 -> 1204 successful inputs out of1839
is an exact-input metrics-reuse calculation, not fresh full-corpus regeneration
or navigation. Diagnostic off-type losses remain visible rather than cherry-picked.

The corpus coverage ledger distinguishes 477 source lexical candidates from
674 older broad associations (including next/next-to). Neither count is a count
of confirmed semantic errors. Other four requested error categories remain
unchanged. Source-code publication preserves original experimental source IDs
and receipts; prompt-equivalence proof does not relabel them as new generation.
