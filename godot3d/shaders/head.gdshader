// 頭部：把角色臉部照片投影在曲面頭的正面，邊緣柔和融進膚色（不是平面貼紙）。
// 頭部網格是單位大小（約 -1～1），節點再縮放成真實尺寸。
shader_type spatial;
render_mode blend_mix, depth_draw_opaque, cull_back, diffuse_burley, specular_schlick_ggx;

uniform sampler2D face_tex : source_color, filter_linear_mipmap, repeat_disable;
uniform vec4 skin : source_color = vec4(0.86, 0.70, 0.60, 1.0);
uniform vec4 crop = vec4(0.5, 0.40, 0.33, 0.36);
uniform vec2 mask_c = vec2(0.0, -0.16);
uniform vec2 mask_r = vec2(0.80, 0.90);
uniform float talk = 0.0;
uniform float mouth_y = -0.52;
uniform float self_lit = 0.10;
uniform float tint_amt = 0.0;
uniform vec4 tint : source_color = vec4(1.0, 0.5, 0.45, 1.0);

varying vec3 p;
varying vec3 n;

void vertex() {
	p = VERTEX;
	n = NORMAL;
}

void fragment() {
	vec2 q = p.xy;
	float qy = q.y;
	float k = talk * 0.12;
	if (qy < mouth_y) {
		qy = mouth_y + (qy - mouth_y) * (1.0 - k);
	}
	vec2 uv = crop.xy + vec2(q.x * crop.z, -qy * crop.w);
	vec3 ph = texture(face_tex, uv).rgb;
	// 張嘴時，嘴線附近加一點陰影
	float gap = (1.0 - smoothstep(0.0, 0.02 + 0.05 * talk, abs(q.y - mouth_y + 0.02 * talk))) * talk;
	ph *= 1.0 - gap * 0.45;
	float front = smoothstep(0.20, 0.62, n.z);
	float m = length((q - mask_c) / mask_r);
	float mask = (1.0 - smoothstep(0.78, 1.0, m)) * front;
	vec3 col = mix(skin.rgb, ph, mask);
	// 發燒的紅臉頰（劇情用）
	float cheek = (1.0 - smoothstep(0.0, 0.35, length(vec2(abs(q.x) - 0.42, q.y + 0.30)))) * tint_amt;
	col = mix(col, col * tint.rgb * 1.25, cheek * 0.5);
	ALBEDO = col;
	ROUGHNESS = 0.6;
	SPECULAR = 0.32;
	EMISSION = col * self_lit * (0.4 + 0.6 * mask);
}
