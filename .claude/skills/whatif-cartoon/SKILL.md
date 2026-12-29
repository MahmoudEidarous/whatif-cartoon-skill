---
name: whatif-cartoon
description: Make a "What if...?" cartoon in code, in the style that is all over YouTube - soft 3D places, flat round-headed people, one narrator talking to "you". Use when someone asks for a What If video, an animated story about "you", or a 3D cartoon short.
---
# What If cartoons

You write, voice, draw, light, film and score a short cartoon. No video model, no image model, no animation program: every wall, face and sound is code. The people, places and camera are ready in `engine/`. The story is your job, and the story is what makes these videos work.

## The story: seven rules

1. **Say "you".** Present tense, short sentences, 3 to 12 words. The viewer is the hero.
2. **Start with something everybody has at home.** A slipper, a sock, a sofa. Then break one rule of the world, only one, and take it seriously.
3. **Start inside the trouble.** The first sentence is already the problem. No hello, no title.
4. **Every scene is bigger than the last.** Room, street, city, moon. The hero has a clever plan each time and the thing beats it.
5. **One true fact, in chalk.** Stop the story once, darken the picture, draw one real fact with a real number and let it push the story on. Look it up. Give the source at the end of your answer.
6. **Every small joke comes back.** Whatever you show early must matter later.
7. **End on a feeling, then a joke.** Something quiet and warm, then the last picture turns it round. The title appears only there.

## The pictures

- 45 to 80 seconds. One shot for each sentence, 1 to 4 seconds a shot. **A new size, place or angle every time**: never two shots in a row from the same camera.
- Camera height is a feeling. Low looking up = scary or strong. High looking down = small and lost. Eye height, close = we care.
- The person or the thing fills at least half of the height. If the middle is empty, move in.
- Faces tell the joke. Change the face **on** the word. Hold a bored face for half a second before panic: that pause is the laugh.
- People move on every second picture (`w`), the camera on every one (`u`). That is why it feels hand drawn. Keep it.
- One warm sun, soft shadows. For danger turn the light orange or purple and use `tint`.
- Words on screen only for a number or one shout. No subtitles.
- Your own people. Change colors, clothes and hair. Never copy another channel's hero.

## How to work

1. Read `example/story.py` and `example/film.js`: a finished film of 43 seconds. Look in `engine/sets.js`, `cast.js`, `fx.js` only for what you need.
2. Write the story first: about 12 to 24 lines. Read it once as a viewer who has seen everything, and rewrite the weakest three lines.
3. `story.py`: the lines and the shots. Record the voice **before** you draw, because the voice decides how long each shot is.
4. `film.js`: places first, then one function for each shot. After every three or four shots, look at the pictures. Really open them.
5. When all shots exist look at `all`, name the five weakest pictures, fix them, look again. Then check two or three moments inside each long shot: does something change?
6. `sound.py`: music, and one sound on every cut, step, hit and joke. Silence before the big moment.
7. Render, and tell the person where the film is.

Write and change files with your file tools, never inside shell commands. Stay in the project folder: no `cd`. Run one short plain command at a time, exactly like these. Work in the main window, without helpers, so the person can watch.

```bash
python3 .claude/skills/whatif-cartoon/engine/voice.py
bash .claude/skills/whatif-cartoon/engine/look.sh look1.jpg door:0.4 door:1.2 run:0.5
bash .claude/skills/whatif-cartoon/engine/look.sh look2.jpg all
python3 sound.py
bash .claude/skills/whatif-cartoon/engine/render.sh film.mp4 sound.wav
```
First time on a new computer: `bash .claude/skills/whatif-cartoon/engine/setup.sh`. A look takes about half a second a picture, the full film some minutes, because it draws with the processor and leaves the graphics chip free. Only if the person asks for more speed, put `GPU=1` in front.

## The engine in one page

`film.js` is `import{stage}from"/engine/stage.js"; export default function(){const G=stage(); ... return G.film({ shotName(u,w,d,t,fr){ ... FIN({},fr) } })}`. Everything below comes out of `G`. One unit is about one meter. Ground is y 0, the camera usually stands at positive z and looks towards negative z. `V(x,y,z)` is a point.

- **Every shot**: `use("street",sky,fogColor,34,110)` picks the place, `light(sky,ground,soft,sunColor,sun,V(sun place),V(what it shines on))`, then people and things, then `cam(V(where),V(look at),lens 28..45,shake,t,roll)`, and always last `FIN({focus:{x:.5,y:.5,rx:.5,ry:.8,px:5},bloom:.2,vig:.3,post:O=>{...}},fr)`.
- **Places**: `put("room",makeRoom(S))`, `makeStreet`, `makeMoon`; your own is `const g=put("x",new THREE.Group());S.add(g)`. Parts: `rbox(w,h,d,round,material,x,y,z,parent)`, `box`, `cyl`, `ball`, `lathe`, `tube`, `sofa(P,x,z)`, `tree`, `car`, `cloud`, `skyT(top,middle,bottom)`, `wood`, `cv(w,h,ctx=>...)` a drawn picture for `M(0xffffff,{map})`. `M(color)` is a soft matte material for places.
- **People and props** are flat with one thick line: `ink(geometry,flat(color),parent,x,y,z)`. `guy(S,{shirt,dark,pants,shoe,cord,hair,bun,cap})` is a child 1.9 high, `guy(S,{mom:1,shirt,dark,pants,scarf})` a mother; `scale.setScalar(1.24)` for grown-ups. Put everything that is not a place into `hide(a,b,c)` once: it is then hidden and put back to zero at the start of each picture, so each shot sets `visible=true` and places what it needs.
- **Acting**: `who.pose({ex:"wide",look:[.5,0],l:V(..),r:V(..),hl:"open",hr:"hold",...})`. Faces: `bored smug talk angry blink calm happy chew pant cry shout wide cross panic`, with `sweat:1`, `blush:1`. Hands `l r` and feet `fl fr` are points around the body: resting hands `V(-.36,.5,.1)`, arms up `V(-.5,1.5,.2)`, feet `V(-.14,0,0)`. `...run(w*19)` runs. To hold a thing: `who.updateMatrixWorld(true);thing.position.copy(who.tip(1))`.
- **Living things**: `sea(S,{w,d,y,hot,mid,crust,crack})` lava, water, slime, chocolate, with `.go(t)` and `.height(x,z,t)` for floating things; `rise(S,n,{col})` sparks, steam, bubbles; `burst(S,n,i=>mesh)` pieces that fly out.
- **On top** (inside `post`): `txt(O,"900 km/h",x,y,size,"#ffd84a",tilt,back((u-1)/.25))` a word that pops, `speed(O,.8,fr)` speed lines, `flash(O,Math.floor((u-hit)*24),x,y)` an impact, `board(O,k)` then `chalk(O,arc(...)|seg(...),amount)` and `note(O,"text",x,y,size)` for the fact, `title(O,"WHAT IF ...","...?",u-(d-1.4))` at the very end. The picture is 1920 x 1080.
- **Time**: `at("v3",t)` seconds since a line began, `ss(a,b,x)` soft 0 to 1, `back(x)` with a little overshoot, `mix(a,b,k)`, `clamp`.

`sound.py` starts like the example's and uses `m.add(sound,second,loudness,left/right,room)`, `S["shot"]`, `DU["shot"]`, `VO["v3"]`, and the sounds `pluck bell pad flute drum tick knock swell metal gliss noise`, plus `tune crash whoosh pop boing`. It ends with `save()`.

## Traps

- A shot name in `story.py` without the same function in `film.js` stops the film. Names must match.
- `hide(...)` resets people, not places: if you move a wall or the rug in one shot, put it back in the others.
- Things on the floor and the floor at the same height flicker. Lift one by 0.02.
- Big flat walls look cheap. Add a line of wood, a picture, a shadow.
- A held thing needs `updateMatrixWorld(true)` first, or it floats one picture behind.
