<!-- Source: VulcanEon/awesome-gpt-image-2.5-prompts (MIT), docs/REFINEMENTS.md. 20 refinement recipes. -->
# 20 editing recipes / 20 条配套修改提示词

Original companion recipes by gptimage25.ai. These are untested editing briefs, not additional sourced image cases. Start from an accepted image, change one thing, and compare the result. Replace bracketed placeholders before use. English and Chinese versions below express the same instructions.

本页为原创配套编辑指令，未逐条生图测试，不冒充新的来源案例。先保存认可的图，再单独改一项并对比。使用前替换方括号变量。

[Back to gallery](../README.md#gallery) · [中文画廊](../README.zh-CN.md#gallery)

<a id="protect-identity"></a>
## 01. Protect a face during restyling / 改风格时保护人物身份

**Input:** Original portrait plus latest output

```text
Compare image 1, the identity reference, with image 2, the latest styled version. In image 2 correct only the face to restore image 1's eye spacing, nose shape, jaw contour and age appearance. Retain image 2's pose, clothing, framing and light. Do not beautify or change skin tone.
```

**输入:** 原始肖像与最新成图

```text
对比图 1 身份参考和图 2 最新风格图。只修正图 2 的脸，恢复图 1 的眼距、鼻形、下颌轮廓与年龄感。保留图 2 的姿勢、服装、构图和光线。不美化，不改变肤色。
```

<a id="remove-stray-type"></a>
## 02. Remove invented lettering / 清理擅自生成的文字

**Input:** Output with unwanted text

```text
Remove the unsolicited lettering on [EXACT OBJECT OR REGION]. Rebuild that surface as plain [MATERIAL] under the existing light. Protect all approved text elsewhere, along with the person's face, object silhouettes and crop. Do not replace the removed words with symbols or different words.
```

**输入:** 带有多余文字的成图

```text
移除[明确物件或区域]上未要求的文字，按现有光线将表面修复为素色[材质]。保护其他位置的已确认文字、人物面容、物体轮廓和裁切。不以符号或其他词替换被移除的文字。
```

<a id="headline-replacement"></a>
## 03. Replace one headline / 只替换一处标题

**Input:** Approved poster and exact new copy

```text
Replace only the headline [OLD TEXT] with [NEW TEXT]. Use the existing headline box, alignment and color. Permit a two-line break if necessary, but do not overlap the subject. Keep all secondary text, dates, product details and background objects as they are. Return one edited poster.
```

**输入:** 已确认海报与准确新文案

```text
只把标题[旧文字]替换为[新文字]。沿用标题框、对齐和颜色，必要时允许分两行，但不能遮住主体。保留副文案、日期、产品细节和背景物件，输出一张修改海报。
```

<a id="outpaint-vertical"></a>
## 04. Adapt a horizontal image to vertical / 横图扩展为竖图

**Input:** Approved horizontal image

```text
Adapt this composition to 4:5 portrait by extending the set above and below. Preserve the full person, shoes and product. Continue the existing wall, floor and shadow directions. Keep the headline legible with its current wording. Do not stretch the person, crop the feet or create a second subject.
```

**输入:** 已确认横图

```text
向上下扩展场景，将构图改为 4:5 竖版。保留完整人物、鞋与产品，延续墙面、地面和阴影方向。标题原文不变且可读。不拉伸人物、不裁脚、不生成第二个主体。
```

<a id="one-background-variant"></a>
## 05. Create one controlled background variant / 创建单变量背景版本

**Input:** One approved master image

```text
From this master image, change only the backdrop color to [COLOR]. Preserve garment colors, skin, object locations, lettering, crop and light direction. Recalculate only the slight colored bounce that the new wall would physically create. Do not add set pieces. Produce one variant from this original master.
```

**输入:** 一张已确认母版

```text
以这张母版为基础，只把背景改为[颜色]。保留服装颜色、皮肤、物件位置、文字、裁切与光向。仅微调新墙色自然产生的反射色。不加布景物件，从原始母版生成一个版本。
```

<a id="product-label-repair"></a>
## 06. Restore a product label / 恢复产品标签

**Input:** Original packshot and edited scene

```text
Use image 1 as the label reference. In image 2, correct only the front label to match its exact supplied spelling, color blocks and logo placement. Keep bottle shape, cap, hand grip and scene unchanged. Match the label to the existing perspective; do not add health, performance or certification claims.
```

**输入:** 原产品图与场景成图

```text
以图 1 为标签参考，只修正图 2 的正面标签，匹配原图准确拼写、色块与标志位置。瓶形、盖子、握持手和场景不变。标签适应现有透视，不添加健康、性能或认证宣传。
```

<a id="material-swap"></a>
## 07. Change material while retaining geometry / 保持几何的材质替换

**Input:** Approved product or room image

```text
Change the [OBJECT] surface from [OLD MATERIAL] to [NEW MATERIAL]. Preserve its silhouette, thickness, dimensions, seams and position. Let the new surface respond to the current light with appropriate roughness. Keep neighboring objects and background textures untouched. No additional bevels, handles or ornament.
```

**输入:** 已确认产品或室内图片

```text
把[物件]表面从[原材质]改为[新材质]。保留轮廓、厚度、尺寸、缝线与位置，让新表面以合理粗糙度响应当前光线。相邻物件与背景纹理不变，不新增倒角、把手或装饰。
```

<a id="fix-contact-shadow"></a>
## 08. Ground a floating subject / 修复悬浮感

**Input:** Image with missing contact shadow

```text
Repair only the contact shadow beneath [OBJECT OR FOOT]. Its darkest narrow region should meet the existing contact point and soften outward in the established light direction. Keep object position, floor texture and all other shadows unchanged. Do not move the subject to hide the error.
```

**输入:** 缺少接触阴影的图片

```text
只修复[物体或脚]下方的接触阴影。最暗的狭窄区域紧贴当前接触点，再按既有光向向外柔化。物体位置、地板纹理和其他阴影不变，不通过移动主体掩盖错误。
```

<a id="natural-skin"></a>
## 09. Reduce waxy skin / 减轻蜡质皮肤

**Input:** Over-smoothed portrait

```text
Restore subtle natural skin texture on the face: fine pores, gentle tonal variation and normal under-eye detail appropriate to the same adult. Preserve identity, expression, skin tone and exposure. Avoid artificial freckles, extra wrinkles, sharpening halos or changes to makeup and hair.
```

**输入:** 过度平滑的肖像

```text
恢复同一成年人脸部自然细纹理：细毛孔、轻微色调变化和正常眼下细节。保留身份、表情、肤色和曝光。不硬加雀斑、皱纹、锐化光晕，不改变妆容或头发。
```

<a id="motion-blur-isolation"></a>
## 10. Keep motion blur off the subject / 让运动模糊避开主体

**Input:** Action image with a smeared subject

```text
Retain the background train's horizontal motion blur. Restore sharp contours and natural detail only to the foreground face, hands and flowers using the attached reference. Keep the current composition and lighting. Do not sharpen the train, add speed lines or introduce a second blur direction.
```

**输入:** 主体被涂抹的动作图

```text
保留背景列车的水平运动模糊。利用参考图，只恢复前景脸、手和花朵的清楚轮廓与自然细节。当前构图和光线不变。不锐化列车，不加速度线或第二种模糊方向。
```

<a id="repair-hand-grip"></a>
## 11. Repair a product grip / 修正握产品的手

**Input:** Image with a malformed grip

```text
Correct only the hand holding [PRODUCT]. Show five anatomically plausible digits, with the thumb opposing the fingers and realistic pressure at contact points. Preserve the product outline and label, wrist location, sleeve and camera angle. Do not add a second supporting hand or hide the product.
```

**输入:** 握持关系错误的图片

```text
只修正握着[产品]的手。五指解剖合理，拇指与其余手指形成对握，接触点有真实受力。保留产品外形与标签、手腕位置、袖口和镜头角度。不新增支撑手，不遮住产品。
```

<a id="repair-grid"></a>
## 12. Repair a sequence grid / 修正序列网格

**Input:** Sequence sheet and intended row/column count

```text
Reformat the supplied poses into exactly [ROWS] rows and [COLUMNS] columns of equally sized cells. Preserve pose order, character identity, outfit and camera. Use uniform empty gutters. Show one complete pose per cell without cutting off extremities. Do not add numbering or invent additional poses.
```

**输入:** 序列表与目标行列数

```text
将提供的姿势重新排列为严格[行数]行、[列数]列、等尺寸的格子。保留动作顺序、角色、服装与机位，格间空白统一。每格完整展示一个姿势，不裁肢端，不加编号或新动作。
```

<a id="sequence-baseline"></a>
## 13. Stabilize character scale / 稳定角色尺寸和基线

**Input:** Pose sheet with drifting scale

```text
Normalize the character's apparent scale across this pose sheet. Use the standing reference for body proportions and the same ground baseline in every cell. Keep each intended action, costume detail and face. Do not force airborne poses onto the floor; retain their deliberate vertical displacement relative to that common baseline.
```

**输入:** 角色尺寸漂移的姿势表

```text
统一姿势表里的角色视觉尺寸。按站立参考保持身体比例，各格使用同一地面基线。保留动作、服装细节与面容。腾空姿势不强行落地，应保留相对统一基线的合理高度变化。
```

<a id="wardrobe-carry-forward"></a>
## 14. Restore a missing costume layer / 补回消失的服装层

**Input:** Continuity sheet with an identified error

```text
In panel [NUMBER], restore the [GARMENT] already present in the previous panel. Match its color, cut and fastening. Keep the current panel's action and every other garment. Leave all other panels unchanged. The sequence must accumulate clothing; no earlier layer should disappear.
```

**输入:** 已定位错误的连续分镜

```text
在第[数字]格补回上一格已经出现的[服装]，匹配颜色、剪裁和扣合方式。保留当前格动作与其他衣服，其他格不变。序列应逐层累积，早先服装不能消失。
```

<a id="fixed-camera-next-frame"></a>
## 15. Specify one next frame / 明确指定下一帧

**Input:** Accepted frame and exact next action

```text
Use this image as the fixed scene reference. Create one next frame where [ONE SMALL ACTION]. Retain camera position, focal character, costume, background geometry and light. Change only the body parts needed for that action, with physically connected joints. Do not produce a collage or add scene transitions.
```

**输入:** 已确认画面与下一动作

```text
将此图作为固定场景参考，生成发生[一个小动作]的下一帧。保留机位、主角、服装、背景几何和光线。只改变完成动作所需部位，关节物理连接合理。不输出拼贴，不增加转场。
```

<a id="print-on-tote"></a>
## 16. Apply artwork to fabric / 把平面设计印上布料

**Input:** Flat approved artwork and tote photograph

```text
Place image 1's artwork on the front panel of the tote in image 2. Preserve the design's colors, wording and relative proportions. Let it follow the fabric's existing folds and weave, with subtle ink absorption. Keep the bag silhouette, straps, hand and background unchanged. Do not invent a second logo or print on the straps.
```

**输入:** 确认后的平面图案和帆布包照片

```text
将图 1 的图案印在图 2 帆布包前片。保留颜色、文字和相对比例，让图案顺应原有褶皱与织纹，呈现轻微油墨吸收。包形、肩带、手与背景不变，不另造标志，不把图案印到肩带上。
```

<a id="screen-scene"></a>
## 17. Build a scene around a screenshot / 围绕界面截图搭建场景

**Input:** A screenshot with private information removed

```text
Create a clean promotional scene around the supplied interface: a near-front-facing laptop on a pale desk with morning side light. Use the screenshot only for screen content, keeping its hierarchy and layout. Leave the right third empty for copy added later. Add no readable text elsewhere. Keep reflections weak enough to preserve screen legibility.
```

**输入:** 已去除隐私信息的截图

```text
围绕输入界面制作干净宣传场景：浅色桌上近正面的笔记本电脑，清晨侧光。截图仅用于屏幕内容，保留信息层级和版式。右侧三分之一留给后续加字，其他位置不出现可读文字。反光不能妨碍屏幕可读性。
```

<a id="diagram-cleanup"></a>
## 18. Clean up a supplied diagram / 整理已有草图图解

**Input:** Sketch plus exact node/edge list

```text
Redraw this sketch as a tidy flat diagram. The attached node and edge list is authoritative: preserve every label and connection direction. Improve spacing, alignment and contrast only. Keep crossing lines distinguishable and use one consistent arrow style. Do not add explanations, invent nodes or turn it into a decorative 3D scene.
```

**输入:** 草图与准确节点、连线清单

```text
把草图重画为整洁平面图解。以所附节点与边清单为准，保留全部标签和连接方向。只优化间距、对齐与对比度。交叉线清楚可辨，箭头样式统一。不增加解释或节点，不做成装饰性 3D 场景。
```

<a id="product-isolation"></a>
## 19. Request a clean product isolation / 请求干净产品抠图

**Input:** Clear original packshot

```text
Isolate the supplied product with a small margin on every side. Retain its exact outline, label, cap and material. Remove the original room, floor and cast shadow. Request a transparent export if the selected tool supports it; otherwise use a uniform neutral background for later masking. Do not paint a checkerboard into the picture.
```

**输入:** 清楚的原产品照

```text
将输入产品单独分离，四周保留少量边距，保留准确轮廓、标签、盖子与材质。移除原房间、地面与投影。若所选工具支持，请求透明导出；否则用均匀中性背景便于后续蒙版。不要把棋盘格画进图片。
```

<a id="negative-space"></a>
## 20. Make intentional space for copy / 为文案制造明确留白

**Input:** Approved scene with a crowded copy area

```text
Clear the upper-left quarter of this composition by removing only the small background decorations there. Continue the existing wall texture and light. Preserve the person, product, main set geometry and crop. Keep that area low contrast and unlettered so a designer can add copy later. Do not move the main subject or erase approved text elsewhere.
```

**输入:** 文案区域过于拥挤的已确认画面

```text
只移除左上四分之一范围内的小背景装饰，延续墙面纹理与光线。人物、产品、主要布景几何与裁切不变。该区域保持低对比且无字，方便设计师后续加文案。不移动主体，不删除其他位置的已确认文字。
```

## Delivery checks / 交付检查

For exact screen pixels, labels or long copy, composite the approved original asset after generating the scene. Inspect an exported alpha channel instead of trusting a checkerboard preview. Measure actual sprite-sheet cells before slicing. A generated diagram needs a node-and-edge comparison; visual polish does not establish correctness.

界面像素、标签与长文案需要严格一致时，在生成场景后合成已确认的原素材。透明图要查实际 alpha 通道，不能相信棋盘格预览。精灵图切分前先量格子；图解要核对节点和连线，漂亮不代表正确。
