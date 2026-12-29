"""The words and the shots. python3 engine/voice.py reads this."""
VOICES={"you":"en-US-AndrewNeural","mom":"en-US-AvaNeural"}
# id: (sentence, voice, speed)
LINES={
 "v1":("You just broke your mom's favourite vase.","you","+10%"),
 "v2":('She says nothing.',"you","+4%"),
 "v3":('She takes off one slipper.',"you","+6%"),
 "v4":('So you run.',"you","+12%"),
 "v5":('Ten streets away, you are finally safe.',"you","+10%"),
 "v6":('Then the slipper turns the corner.',"you","+8%"),
 "v7":('One throw a day, for eleven years.',"you","+12%"),
 "v8":('Four thousand and fifteen throws.',"you","+12%"),
 "v9":('Zero misses.',"you","+0%"),
 "v10":('So you take a plane. Nine hundred kilometres an hour.',"you","+12%"),
 "v11":('The slipper is doing nine hundred and one.',"you","+8%"),
 "v12":('So you go to the moon. No air. No sound. No slipper.',"you","+8%"),
 "v13":('Almost.',"you","+0%"),
 "v14":('It stops, one centimetre from your nose.',"you","+8%"),
 "v15":('And there is a note.',"you","+6%"),
 "v16":('Come home. The food is getting cold.',"mom","+0%"),
 "v17":('She was never angry.',"you","+4%"),
 "v18":('Until you broke the second vase.',"you","+8%"),
 "v19":('And she still has one slipper left.',"you","+2%"),
}
# (shot, wait before the first line, [(line, pause after it)], hold after the last line)
SHOTS=[
 ("vase",.12,[("v1",0)],.75),
 ("stare",.95,[],0),
 ("door",.12,[("v2",0)],.35),
 ("hand",.1,[("v3",0)],.55),
 ("run",.1,[("v4",0)],.6),
 ("safe",.15,[("v5",0)],.35),
 ("corner",.1,[("v6",0)],.5),
 ("chalk",.15,[("v7",.15),("v8",.25),("v9",0)],.55),
 ("plane",.1,[("v10",0)],.4),
 ("wing",.2,[("v11",0)],.65),
 ("moon",.2,[("v12",0)],.6),
 ("almost",.55,[("v13",0)],.5),
 ("nose",.45,[("v14",0)],.35),
 ("note",.15,[("v15",.3),("v16",0)],.55),
 ("dinner",.2,[("v17",0)],.55),
 ("second",.15,[("v18",0)],.7),
 ("last",.25,[("v19",0)],1.7)]
