
uniform vec4 base_color : source_color = vec4(0.8, 0.8, 0.8, 1.0);
uniform vec4 color2 : source_color = vec4(0.6, 0.6, 0.6, 1.0);
uniform vec4 color3 : source_color = vec4(0.4, 0.4, 0.4, 1.0);
uniform int pattern = 0;
uniform float scale = 1.0;
uniform float roughness_v : hint_range(0.0, 1.0) = 0.8;
uniform float metallic_v : hint_range(0.0, 1.0) = 0.0;
uniform float specular_v : hint_range(0.0, 1.0) = 0.5;
uniform float normal_amt = 0.25;
uniform float normal_scale = 3.0;
uniform float noise_amt = 1.0;
uniform float floor_ao = 0.0;
uniform float sss = 0.0;
uniform float glow = 0.0;
uniform vec4 glow_color : source_color = vec4(1.0, 0.75, 0.35, 1.0);
uniform float vcol_ao = 0.0;
uniform float rim_amt = 0.0;
uniform sampler2D noise_tex : hint_default_white, filter_linear_mipmap, repeat_enable;
uniform sampler2D noise_nrm : hint_normal, filter_linear_mipmap, repeat_enable;

// 衣服分區（物件座標）
uniform bool region_on = false;
uniform float vneck_top = 0.56;
uniform float vneck_depth = 0.12;
uniform float vneck_halfw = 0.07;
uniform vec4 region_color : source_color = vec4(0.2, 0.3, 0.5, 1.0);
uniform vec4 piping_color : source_color = vec4(0.15, 0.2, 0.35, 1.0);
uniform float piping_w = 0.0;
uniform float lower_y = -10.0;
uniform vec4 lower_color : source_color = vec4(0.2, 0.2, 0.25, 1.0);
uniform int lower_pattern = 8;
uniform float front_line = 0.0;
uniform vec4 line_color : source_color = vec4(0.2, 0.2, 0.2, 1.0);
uniform float hem_y = -10.0;

varying vec3 p_obj;
varying vec3 n_obj;
varying vec3 p_world;
varying vec4 vcol;

void vertex() {
	p_obj = VERTEX;
	n_obj = NORMAL;
	p_world = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	vcol = COLOR;
}

float nz(vec2 uv) { return texture(noise_tex, uv).r; }

vec3 pat(int kind, vec2 uv, vec3 base, vec3 c2, vec3 c3, out float rough_mod) {
	rough_mod = 0.0;
	float n1 = nz(uv * 0.37);
	float n2 = nz(uv * 2.3);
	vec3 col = base;
	if (kind == 0) {
		col = base * (0.95 + 0.10 * n1 * noise_amt);
	} else if (kind == 1) {
		col = base * (0.93 + 0.12 * n1);
		float sp = smoothstep(0.70, 0.73, nz(uv * 6.1 + 3.1));
		float sw = smoothstep(0.72, 0.75, nz(uv * 7.3 + 9.7));
		col = mix(col, c2, sp * 0.7);
		col = mix(col, vec3(0.97), sw * 0.5);
		rough_mod = (n2 - 0.5) * 0.15;
	} else if (kind == 2) {
		vec2 g = fract(uv);
		float e = min(min(g.x, 1.0 - g.x), min(g.y, 1.0 - g.y));
		float line = 1.0 - smoothstep(0.0, 0.035, e);
		col = mix(base * (0.96 + 0.08 * n2), c2, line);
		rough_mod = line * 0.4;
	} else if (kind == 3) {
		float ring = fract((uv.y * 0.9 + n1 * 1.7 + nz(uv * vec2(0.2, 3.0)) * 0.4) * 5.0);
		col = mix(base, c2, smoothstep(0.35, 0.95, ring) * 0.55);
		col *= 0.95 + 0.08 * n2;
	} else if (kind == 4) {
		float s = fract(uv.x);
		col = mix(base, c2, smoothstep(0.58, 0.62, s) * (1.0 - smoothstep(0.86, 0.90, s)));
		col = mix(col, c3, smoothstep(0.44, 0.46, s) * (1.0 - smoothstep(0.48, 0.50, s)));
		col *= 0.96 + 0.06 * n2;
	} else if (kind == 5) {
		vec2 q = uv;
		q.x += step(0.5, fract(q.y * 0.5)) * 0.5;
		vec2 g = fract(q) - 0.5;
		float d = length(g);
		col = mix(base, c2, 1.0 - smoothstep(0.13, 0.18, d));
		col *= 0.96 + 0.06 * n2;
	} else if (kind == 6) {
		float v = abs(fract(uv.x) - 0.5) * 2.0;
		float ch = fract(uv.y * 1.5 + v * 0.6);
		float rib = smoothstep(0.15, 0.5, abs(ch - 0.5) * 2.0);
		col = base * (0.80 + 0.28 * rib);
		col = mix(col, c2, step(0.92, fract(uv.y * 0.125)) * 0.6);
		rough_mod = 0.1;
	} else if (kind == 7) {
		float a = smoothstep(0.45, 0.55, fract(uv.x));
		float b = smoothstep(0.45, 0.55, fract(uv.y));
		col = mix(base, c2, (a + b) * 0.33);
		col *= 0.96 + 0.06 * n2;
	} else if (kind == 8) {
		float f = 0.5 + 0.5 * sin(uv.x * 6.2831 * 4.0) * sin(uv.y * 6.2831 * 4.0);
		col = base * (0.93 + 0.10 * f) * (0.96 + 0.07 * n1);
	} else if (kind == 9) {
		float a = atan(p_obj.x, p_obj.z);
		float s1 = nz(vec2(a * 2.2, p_obj.y * 0.12));
		float s2 = nz(vec2(a * 7.0, p_obj.y * 0.3) + 4.0);
		col = base * (0.70 + 0.45 * s1 + 0.20 * (s2 - 0.5));
		rough_mod = -0.1;
	} else if (kind == 10) {
		col = base * (0.92 + 0.10 * nz(uv * vec2(0.3, 12.0)));
	}
	return col;
}

void fragment() {
	vec3 an = abs(n_obj);
	vec2 uv;
	vec3 T;
	vec3 B;
	if (an.x > an.y && an.x > an.z) { uv = p_obj.zy; T = vec3(0.0, 0.0, 1.0); B = vec3(0.0, 1.0, 0.0); }
	else if (an.y > an.z) { uv = p_obj.xz; T = vec3(1.0, 0.0, 0.0); B = vec3(0.0, 0.0, 1.0); }
	else { uv = p_obj.xy; T = vec3(1.0, 0.0, 0.0); B = vec3(0.0, 1.0, 0.0); }
	uv *= scale;

	float rm = 0.0;
	vec3 col = pat(pattern, uv, base_color.rgb, color2.rgb, color3.rgb, rm);

	if (region_on) {
		float rm2 = 0.0;
		if (p_obj.y < lower_y) {
			col = pat(lower_pattern, uv, lower_color.rgb, lower_color.rgb * 0.85, lower_color.rgb * 0.7, rm2);
		} else if (p_obj.z > 0.0) {
			float ax = abs(p_obj.x);
			float edge = vneck_top - vneck_depth * clamp(1.0 - ax / vneck_halfw, 0.0, 1.0);
			if (ax < vneck_halfw && p_obj.y > edge) {
				col = pat(8, uv, region_color.rgb, region_color.rgb, region_color.rgb, rm2);
			} else if (piping_w > 0.0 && ax < vneck_halfw + piping_w && p_obj.y > edge - piping_w) {
				col = piping_color.rgb;
			} else if (front_line > 0.0 && ax < front_line) {
				col = line_color.rgb;
			}
		}
		if (p_obj.y < hem_y + 0.012 && p_obj.y > hem_y - 0.004) {
			col *= 0.78;
		}
	}

	if (vcol_ao > 0.0) {
		col *= mix(1.0, vcol.r, vcol_ao);
	}
	if (floor_ao > 0.0) {
		float k = smoothstep(0.0, 0.35, p_world.y);
		col *= mix(1.0, 0.72 + 0.28 * k, floor_ao);
	}
	ALBEDO = col;
	ROUGHNESS = clamp(roughness_v + rm, 0.05, 1.0);
	METALLIC = metallic_v;
	SPECULAR = specular_v;

	vec3 tn = texture(noise_nrm, uv * normal_scale / max(scale, 0.001)).rgb * 2.0 - 1.0;
	vec3 Tv = normalize(mat3(VIEW_MATRIX) * (mat3(MODEL_MATRIX) * T));
	vec3 Bv = normalize(mat3(VIEW_MATRIX) * (mat3(MODEL_MATRIX) * B));
	NORMAL = normalize(NORMAL + (Tv * tn.x + Bv * tn.y) * normal_amt);

	vec3 em = vec3(0.0);
	if (sss > 0.0) { em += col * sss; }
	if (glow > 0.0) { em += glow_color.rgb * glow; }
	if (rim_amt > 0.0) {
		float r = pow(1.0 - clamp(dot(NORMAL, VIEW), 0.0, 1.0), 3.0);
		em += col * r * rim_amt;
	}
	EMISSION = em;
}
