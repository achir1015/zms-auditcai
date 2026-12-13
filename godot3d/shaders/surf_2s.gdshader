// 雙面版（窗簾、被子、圍裙）
shader_type spatial;
render_mode blend_mix, depth_draw_opaque, cull_disabled, diffuse_burley, specular_schlick_ggx;
#include "res://shaders/surf.gdshaderinc"
