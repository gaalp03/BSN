# 07 - Cheetah hunt  |  music: Dxrk ダーク - RAVE (SoundCloud, official), drop 16.06s, 120 bpm
# sources (Dailymotion): Our Planet - Cheetah Hunt clip (x758igu), BBC Earth - Dynasties II cheetah cubs (x8ikdnz)
W_ = '/home/user/BSN/work/07_gepard/'
SOURCES = {'op': dict(path=W_ + 'src/ourplanet.mp4', crop=(1920, 930, 0, 0)), 'bbc': dict(path=W_ + 'src/bbc.mp4')}
OUT = W_ + 'video_only.mp4'
MUSIC = W_ + 'music/rave.wav'
DROP = 6.5
MSTART = 16.064 - DROP
P = 0.5
B = [round(DROP + i * P, 3) for i in range(31)]
TEND = B[30]
A = 'auto'
AN = (15, 16, 17, 18, 19, 20, 21, 22, 23)        # COCO animals
SHOTS = [
    dict(t0=0.0, t1=2.3, src='op', ss=12.0, sp=0.8, cx=A, cls=AN, z=[(0, 1.0), (1, 1.08)], inn='none', pre=True),
    dict(t0=2.3, t1=4.2, src='op', ss=25.0, sp=0.8, cx=A, cls=AN, mode='auto', inn='soft', pre=True),
    dict(t0=4.2, t1=5.5, src='op', ss=51.0, sp=0.8, cx=A, cls=AN, z=[(0, 1.0), (1, 1.08)], inn='soft', pre=True),
    dict(t0=5.5, t1=DROP, src='op', ss=60.0, sp=0.7, cx=A, cls=AN, z=[(0, 1.0), (1, 1.25)], inn='cut', pre=True),
    dict(t0=B[0], t1=B[2], src='op', ss=75.5, cx=A, cls=AN, mode='auto', inn='hit'),
    dict(t0=B[2], t1=B[3], src='op', ss=82.5, cx=A, cls=AN, mode='auto', inn='cut'),
    dict(t0=B[3], t1=B[4], src='op', ss=88.5, cx=A, cls=AN, mode='auto', inn='whip', dir=1),
    dict(t0=B[4], t1=B[6], src='op', ss=96.0, cx=A, cls=AN, mode='auto', inn='cut'),
    dict(t0=B[6], t1=B[7], src='op', ss=101.0, cx=A, cls=AN, mode='auto', inn='glitch'),
    dict(t0=B[7], t1=B[8], src='op', ss=77.0, cx=A, cls=AN, mode='auto', inn='cut'),
    dict(t0=B[8], t1=B[10], src='op', ss=106.5, cx=A, cls=AN, mode='auto', inn='zoomin'),
    dict(t0=B[10], t1=B[11], src='op', ss=113.0, cx=A, cls=AN, mode='auto', inn='cut'),
    dict(t0=B[11], t1=B[12], src='op', ss=20.0, cx=A, cls=AN, inn='cut'),
    dict(t0=B[12], t1=B[14], src='op', ss=118.5, cx=A, cls=AN, mode='auto', inn='whip', dir=-1),
    dict(t0=B[14], t1=B[15], src='bbc', ss=2.0, cx=A, cls=AN, inn='cut'),
    dict(t0=B[15], t1=B[16], src='op', ss=80.0, cx=A, cls=AN, mode='auto', inn='glitch'),
    dict(t0=B[16], t1=B[18], src='op', ss=132.5, cx=A, cls=AN, mode='auto', inn='cut'),
    dict(t0=B[18], t1=B[19], src='bbc', ss=92.5, cx=A, cls=AN, inn='cut'),
    dict(t0=B[19], t1=B[20], src='op', ss=92.0, cx=A, cls=AN, mode='auto', inn='cut'),
    dict(t0=B[20], t1=B[22], src='op', ss=140.0, cx=A, cls=AN, mode='auto', inn='zoomin'),
    dict(t0=B[22], t1=TEND, src='bbc', ss=140.0, sp=[(0, 0.9), (.1, 0.6), (1, 0.6)], cx=.33, z=[(0, 1.0), (1, 1.06)], inn='hit'),
]
CAPS = [
    dict(t0=0.35, t1=DROP, lines=['Amikor bemondják,', 'hogy ma rántott hús', 'van a menzán:'], sizes=[76, 76, 76], y=1340),
    dict(t0=DROP, t1=B[22], lines=['Én a csengetés után:'], sizes=[90], y=330, pop=0.22),
    dict(t0=B[23], t1=TEND, lines=['Az utolsó adag', 'az enyém.'], sizes=[92, 92], y=1450, pop=0.2),
]
FLASH = [(4.2, 0.2, 4), (5.5, 0.3, 5), (B[8], .25, 5), (B[23], .3, 6)]
PULSE = [(B[i], 0.022) for i in range(23, 30)] + [(B[i] + P / 2, 0.012) for i in range(0, 22, 2)]
LEAK = [(B[0] + 0.05, 0.5, (255, 190, 80)), (B[12], 0.4, (255, 140, 50)), (B[22] + 0.1, 0.6, (255, 170, 80))]
SHAKE = [(B[0], 14, 0.4), (B[4], 10, 0.3), (B[16], 10, 0.3)]
GRADE = dict(
    pre=dict(sat=0.6, con=1.12, lift=(0, .02, .03), gain=(.92, .95, .98), bright=0.88),
    main=dict(sat=1.12, con=1.14, lift=(0, .01, .015), gain=(1.05, 1.0, .92), bright=1.02),
    vig=0.32)
FADEIN = 0.3
FADEOUT = 0.4
SFX = [('whoosh', DROP - 0.47, 0.8), ('impact', DROP - 0.02, 0.9), ('boom', DROP - 0.01, 0.8),
       ('riser', DROP - 1.25, 0.3), ('glitch', B[6], 0.3), ('glitch', B[15], 0.3),
       ('whoosh', B[22] - 0.48, 0.4), ('impact', B[23] - 0.02, 0.5)]
MFADEIN = 0.2
MFADEOUT = 0.4
