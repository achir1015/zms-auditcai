// 介面頭像：圓形裁切＋細邊框
shader_type canvas_item;
uniform vec4 ring : source_color = vec4(1.0);
uniform float ring_w = 0.04;
uniform vec4 crop = vec4(0.12, 0.04, 0.76, 0.62);

void fragment() {
	vec2 c = UV - 0.5;
	float d = length(c) * 2.0;
	vec2 uv = crop.xy + UV * crop.zw;
	vec4 t = texture(TEXTURE, uv);
	vec4 col = t;
	float edge = smoothstep(1.0 - ring_w - 0.02, 1.0 - ring_w, d);
	col.rgb = mix(col.rgb, ring.rgb, edge);
	col.a = 1.0 - smoothstep(0.97, 1.0, d);
	COLOR = col;
}
