#version 300 es
precision mediump float;
uniform sampler2D u_AlbedoTexture;
in vec2 v_TexCoord;
layout(location = 0) out vec4 o_FragColor;
void main() {
  o_FragColor = vec4(texture(u_AlbedoTexture, vec2(v_TexCoord.x, 1.0 - v_TexCoord.y)).rgb, 1.0);
}
