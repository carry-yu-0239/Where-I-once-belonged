#version 330
in vec2 uv;
out vec4 rgba;
uniform sampler2D scene,paper;
uniform vec2 size;
uniform float time;
uniform vec4 ton;
const vec2 dims=vec2(1920,1080);
vec3 tex(vec2 p){return texture(scene,p/dims).bgr;}
vec4 noise(vec2 p){return texture(paper,p*(1./1024.))-.5;}
float L(vec3 a){return dot(a,vec3(.27,.63,.1));}
void main(){
    vec2 p=uv*dims;
    float tick=floor(time*7.);
    vec2 shift=vec2(17.9,24.3)*tick;
    float tween=smoothstep(0.,1.,fract(time*7.));
    vec4 grit=mix(noise(p+shift),noise(p+shift+vec2(17.9,24.3)),tween);
    vec4 z=noise(p);
    vec4 n=noise(p*.023+41.);
    vec4 b=noise(p*.008);
    vec2 w=p+5.*n.xy+9.*b.yw;
    vec2 q=mat2(.88,.475,-.475,.88)*w;
    vec4 stroke=noise(q*vec2(.041,.192));
    vec4 fine=noise(q*vec2(.11,.62)+stroke.rg*.24);
    vec4 raw=noise(w*vec2(.24,.07));
    vec4 wet=mix(noise(w*.31+shift),noise(w*.31+shift+vec2(17.9,24.3)),tween);
    vec2 d = 2.95*stroke.xy+1.9*fine.xy+1.3*z.yw+1.6*n.zw+.96*wet.xy+.48*grit.xy+1.25*raw.yx;
    float letter=0.;
    if(time<6.43 || (time>223. && time<227.) || time>270.){
        letter=smoothstep(.786,.866,uv.y)*(1.-smoothstep(.925,.992,uv.y));
    }
    vec2 center=p+d*(.81-.71*letter);
    vec3 a=tex(center);
    vec3 dx=tex(center+vec2(3.,0))-tex(center-vec2(3.,0));
    vec3 dy=tex(center+vec2(0,3.))-tex(center-vec2(0,3.));
    vec2 tangent=normalize(vec2(-L(dy),L(dx))+.002)*vec2(1.,1.);
    vec3 streak=(tex(center+tangent*3.8)+tex(center-tangent*3.8))*.5;
    vec3 under=(tex(w+vec2(6.,-3.))+tex(w-vec2(5.,0.))+tex(w+stroke.zw*17.))*.33333;
    vec3 paint=mix(a,streak,.28);
    paint=mix(paint,under,.14+.13*stroke.x);
    vec3 soft=(tex(w+vec2(18.,-15.))+tex(w+vec2(-16.,11.))+tex(w-vec2(11.,19.))+tex(w+vec2(24.,3.)))*.25;
    paint=mix(paint,soft,.035);
    float lum=L(paint);
    float edge=clamp(L(dx)+.68*L(dy),-1.,1.);
    float impasto=stroke.r*.125+fine.g*.13+n.r*.072+b.r*.059+raw.a*.079+.041*wet.z+.05*z.g+.049*grit.g;
    float thread=.009*sin(p.x*2.25+n.x*2.2)+.009*cos(p.y*2.19+stroke.g*2.);
    paint+=vec3(1.,.96,.91)*((impasto+thread)*(.39+.82*sqrt(max(lum,0.)))+edge*.093);
    paint=mix(paint,tex(center)+vec3((impasto+thread)*.56),letter*.63);
    paint+=vec3(.037,.009,-.035)*(b.r+n.x+raw.y);
    float l=L(paint);
    paint=mix(paint,vec3(l)*vec3(.75,.98,1.07)+vec3(.02,.045,.063),ton.x*.61);
    paint=mix(paint,paint*vec3(.43,.59,.75)+vec3(-.028,.003,.052),ton.y);
    paint=(paint-.42)*1.075+.42+vec3(.022,.02,.043);
    paint+=max(0.,L(soft)-.58)*vec3(.13,.105,.069);
    vec2 r=(uv-.5)*vec2(1.23,1.);
    paint*=1.043-dot(r,r)*.51;
    paint+=vec3(.92,.8,.66)*ton.z;
    rgba=vec4(clamp(paint,0.,1.)*ton.w,1.);
}
