# 11 - Jumping animals (random edit, no meme text)  |  music: Eternxlkz - BRODYAGA FUNK (SoundCloud, official), drop 19.92s, ~130 bpm
# sources (Dailymotion): Planet Earth II ibex vs fox (x7si0qy), ibex on Cingino dam (x7m88tx, x15zvov), mountain goat on cliff (xar8vza),
#                        baby goats jumping (x6irv16, x7vpovx), Slow Mo Guys - cat jump (x53wf33)
W_ = '/home/user/BSN/work/11_ugralo_allatok/'
SOURCES = {
    'fox': dict(path=W_ + 'src/ibex_fox.mp4'),
    'dam': dict(path=W_ + 'src/goats_dam.mp4'),
    'dam2': dict(path=W_ + 'src/ibex_dam.mp4'),
    'cliff': dict(path=W_ + 'src/goat_cliff.mp4', crop=(840, 1080, 540, 0)),
    'baby': dict(path=W_ + 'src/baby_goats.mp4'),
    'porch': dict(path=W_ + 'src/baby_porch.mp4'),
    'cat': dict(path=W_ + 'src/cat_slowmo.mp4'),
}
OUT = W_ + 'video_only.mp4'
MUSIC = W_ + 'music/brodyaga_funk.wav'
DROP = 6.5
MSTART = 19.923 - DROP
P = 0.4624
B = [round(DROP + i * P, 3) for i in range(33)]
TEND = B[32]
A = 'auto'
AN = (14, 15, 16, 17, 18, 19, 20, 21, 22, 23)
SHOTS = [
    dict(t0=0.0, t1=2.5, src='dam2', ss=9.3, sp=0.8, cx=.5, z=[(0, 1.0), (1, 1.1)], inn='none', pre=True),
    dict(t0=2.5, t1=4.5, src='fox', ss=6.0, sp=0.8, cx=A, cls=AN, z=[(0, 1.0), (1, 1.06)], inn='soft', pre=True),
    dict(t0=4.5, t1=5.6, src='dam', ss=21.0, sp=0.8, cx=A, cls=AN, inn='soft', pre=True),
    dict(t0=5.6, t1=DROP, src='fox', ss=8.6, sp=0.7, cx=A, cls=AN, z=[(0, 1.0), (1, 1.2)], inn='cut', pre=True),
    dict(t0=B[0], t1=B[2], src='fox', ss=12.3, cx=A, cls=AN, inn='hit'),
    dict(t0=B[2], t1=B[3], src='baby', ss=26.0, cx=A, cls=AN, inn='cut'),
    dict(t0=B[3], t1=B[4], src='porch', ss=12.45, cx=A, cls=AN, inn='whip', dir=1),
    dict(t0=B[4], t1=B[6], src='dam', ss=37.5, cx=A, cls=AN, inn='cut'),
    dict(t0=B[6], t1=B[7], src='baby', ss=9.0, cx=A, cls=AN, mode='auto', inn='cut'),
    dict(t0=B[7], t1=B[8], src='cat', ss=49.4, cx=A, cls=AN, inn='glitch'),
    dict(t0=B[8], t1=B[10], src='fox', ss=46.9, cx=A, cls=AN, inn='zoomin'),
    dict(t0=B[10], t1=B[11], src='porch', ss=14.6, cx=A, cls=AN, mode='fit', fitw=0.5, inn='cut'),
    dict(t0=B[11], t1=B[12], src='dam', ss=39.0, cx=A, cls=AN, inn='cut'),
    dict(t0=B[12], t1=B[14], src='baby', ss=30.3, cx=A, cls=AN, inn='whip', dir=-1),
    dict(t0=B[14], t1=B[15], src='dam2', ss=36.5, cx=A, cls=AN, inn='cut'),
    dict(t0=B[15], t1=B[16], src='porch', ss=7.0, cx=A, cls=AN, inn='cut'),
    dict(t0=B[16], t1=B[18], src='dam', ss=33.0, cx=A, cls=AN, inn='cut'),
    dict(t0=B[18], t1=B[19], src='baby', ss=17.0, cx=A, cls=AN, mode='auto', inn='glitch'),
    dict(t0=B[19], t1=B[20], src='dam', ss=18.0, cx=A, cls=AN, bias=0.07, inn='cut'),
    dict(t0=B[20], t1=B[22], src='porch', ss=14.9, cx=A, cls=AN, mode='fit', fitw=0.5, inn='zoomin'),
    dict(t0=B[22], t1=B[23], src='baby', ss=13.0, cx=A, cls=AN, inn='cut'),
    dict(t0=B[23], t1=B[24], src='baby', ss=2.5, cx=A, cls=AN, inn='cut'),
    # deadpan goat stare to finish
    dict(t0=B[24], t1=TEND, src='fox', ss=64.3, sp=[(0, 0.9), (.1, 0.5), (1, 0.5)], cx=A, cls=AN, z=[(0, 1.0), (1, 1.12)], inn='hit'),
]
CAPS = []
FLASH = [(2.5, 0.2, 4), (5.6, 0.3, 5), (B[8], .3, 5), (B[16], .3, 5)]
PULSE = [(B[i], 0.03) for i in range(25, 32)] + [(B[i] + P / 2, 0.015) for i in range(0, 24, 2)]
LEAK = [(B[0] + 0.05, 0.5, (255, 200, 110)), (B[12], 0.4, (255, 160, 80)), (B[24] + 0.1, 0.5, (255, 210, 130))]
SHAKE = [(B[0], 16, 0.4), (B[8], 10, 0.3), (B[16], 12, 0.3)]
GRADE = dict(
    pre=dict(sat=0.6, con=1.12, lift=(0, .02, .04), gain=(.9, .95, 1.0), bright=0.88),
    main=dict(sat=1.15, con=1.12, lift=(0, .01, .01), gain=(1.04, 1.0, .95), bright=1.03),
    vig=0.3)
FADEIN = 0.3
FADEOUT = 0.35
SFX = [('whoosh', DROP - 0.47, 0.8), ('impact', DROP - 0.02, 0.85), ('boom', DROP - 0.01, 0.7),
       ('riser', DROP - 1.25, 0.3), ('glitch', B[7], 0.3), ('glitch', B[18], 0.3),
       ('whoosh', B[24] - 0.48, 0.4), ('tape', B[24] - 0.02, 0.45)]
MFADEIN = 0.2
MFADEOUT = 0.35
