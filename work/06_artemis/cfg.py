# 06 - Rocket launch (Artemis / Starship)  |  music: INTERWORLD - METAMORPHOSIS (SoundCloud, official), drop 10.89s, 87.5 bpm
# sources (Dailymotion): Artemis I launch (space.com x8fls2a), Artemis II cinematic slow-mo 4K (xa7gm4s),
#                         Starship Flight 3 launch highlights (space.com x97a20y, SpaceX footage)
W_ = '/home/user/BSN/work/06_artemis/'
SOURCES = {
    'a1': dict(path=W_ + 'src/a1.mp4'),
    'a2': dict(path=W_ + 'src/a2slow.mp4'),
    'ss': dict(path=W_ + 'src/starship.mp4'),
}
OUT = W_ + 'video_only.mp4'
MUSIC = W_ + 'music/metamorphosis.wav'
DROP = 6.5
MSTART = 10.889 - DROP
P = 0.6854
B = [round(DROP + i * P, 3) for i in range(23)]
TEND = B[22]
H2 = P / 2
SHOTS = [
    dict(t0=0.0, t1=2.2, src='a1', ss=40.0, sp=0.8, cx=.45, z=[(0, 1.0), (1, 1.1)], inn='none', pre=True),
    dict(t0=2.2, t1=4.2, src='a1', ss=64.5, sp=0.8, cx=.5, z=[(0, 1.0), (1, 1.06)], inn='soft', pre=True),
    dict(t0=4.2, t1=5.5, src='ss', ss=0.5, sp=0.8, cx=.32, z=[(0, 1.0), (1, 1.08)], inn='soft', pre=True),
    dict(t0=5.5, t1=DROP, src='a1', ss=137.0, sp=0.7, cx=.5, z=[(0, 1.0), (1, 1.3)], inn='cut', pre=True),
    # DROP: liftoff
    dict(t0=B[0], t1=B[2], src='ss', ss=39.6, cx=.5, inn='hit', shake=6),
    dict(t0=B[2], t1=B[3], src='a1', ss=150.5, cx=.55, inn='cut', shake=5),
    dict(t0=B[3], t1=B[4], src='ss', ss=44.0, cx=.5, inn='cut'),
    dict(t0=B[4], t1=B[5], src='a1', ss=168.0, cx=.5, inn='whipv', dir=-1),
    dict(t0=B[5], t1=B[6], src='ss', ss=50.5, cx=.45, inn='cut'),
    dict(t0=B[6], t1=B[7], src='ss', ss=64.0, cx=.55, inn='glitch'),
    dict(t0=B[7], t1=B[8], src='ss', ss=46.0, cx=.5, inn='cut'),
    dict(t0=B[8], t1=B[9], src='ss', ss=84.5, cx=.35, inn='zoomin'),
    dict(t0=B[9], t1=round(B[9] + H2, 3), src='ss', ss=30.0, cx=.5, inn='cut'),
    dict(t0=round(B[9] + H2, 3), t1=B[10], src='ss', ss=12.5, cx=.5, inn='cut'),
    dict(t0=B[10], t1=B[12], src='a2', ss=58.0, sp=1.0, cx=.49, cy=.55, z=[(0, 1.5), (1, 1.65)], inn='cut'),
    dict(t0=B[12], t1=B[13], src='ss', ss=58.0, cx=.55, inn='whipv', dir=-1),
    dict(t0=B[13], t1=round(B[13] + H2, 3), src='ss', ss=113.0, cx=.5, inn='glitch'),
    dict(t0=round(B[13] + H2, 3), t1=B[14], src='ss', ss=126.5, cx=.5, inn='cut'),
    dict(t0=B[14], t1=B[15], src='a1', ss=176.0, cx=.5, inn='cut'),
    # quiet part of the track: floating above Earth
    dict(t0=B[15], t1=TEND, src='ss', ss=76.2, sp=[(0, 1.0), (.1, 0.5), (1, 0.5)], cx=.45, z=[(0, 1.0), (1, 1.08)], inn='hit'),
]
CAPS = [
    dict(t0=0.35, t1=DROP, lines=['Anya: „Kész', 'a vacsora!”'], sizes=[90, 90], y=1340),
    dict(t0=DROP, t1=B[15], lines=['Én a szobámból:'], sizes=[100], y=330, pop=0.22),
    dict(t0=B[17], t1=TEND, lines=['Anya: „De előbb', 'mosogass el.”'], sizes=[84, 84], y=1450, pop=0.2),
]
FLASH = [(4.2, 0.2, 4), (5.5, 0.3, 5), (B[10], .3, 5), (B[17], .3, 6)]
PULSE = [(B[i], 0.02) for i in range(16, 22)]
LEAK = [(B[0] + 0.1, 0.6, (255, 150, 60)), (B[8], 0.45, (120, 170, 255)), (B[15] + 0.1, 0.6, (255, 170, 110))]
SHAKE = [(B[0], 18, 0.6), (B[2], 10, 0.4)]
GRADE = dict(
    pre=dict(sat=0.6, con=1.12, lift=(0, .02, .045), gain=(.88, .94, 1.0), bright=0.86),
    main=dict(sat=1.1, con=1.12, lift=(0, .015, .03), gain=(1.03, 1.0, .97), bright=1.02),
    vig=0.3)
FADEIN = 0.3
FADEOUT = 0.45
SFX = [('whoosh', DROP - 0.47, 0.8), ('impact', DROP - 0.02, 0.9), ('boom', DROP - 0.01, 0.95),
       ('riser', DROP - 1.25, 0.35), ('glitch', B[6], 0.3), ('glitch', B[13], 0.3),
       ('whoosh', B[15] - 0.48, 0.4), ('tape', B[17] - 0.02, 0.4)]
MFADEIN = 0.2
MFADEOUT = 0.5
