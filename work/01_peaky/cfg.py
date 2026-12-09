# NOTE: CJ source has baked-in glitch transitions at 6.8-7.7s and 14.15-14.95s -> avoided
# 01 - Peaky Blinders  |  music: EXTINC7 (kit), segment 33.83s -> +21.16s, drop at 40.46s (video 6.63)
K = '/home/user/BSN/kit/video01_peaky/src/'
SOURCES = {
    'cj': dict(path=K + 'CJZqUV0bnGk.mp4'),                         # 4K, full frame
    'pa': dict(path=K + 'PawMv7iMPkM.mp4', crop=(3840, 1740, 0, 210)),  # 4K letterboxed
    'br': dict(path=K + 'BRYkQZHafmE.mp4', crop=(2560, 1264, 0, 88)),   # 1440p letterboxed
}
OUT = '/home/user/BSN/work/01_peaky/video_only.mp4'
MUSIC = '/home/user/BSN/work/01_peaky/music/extinc7.wav'
MSTART = 33.83
DROP = 6.63
P = 0.6317                      # beat period
B = [round(DROP + i * P, 3) for i in range(24)]   # beat grid after the drop
TEND = B[23]                    # 21.16

SHOTS = [
    # ---- pre-drop: dark, desaturated, slow
    dict(t0=0.00, t1=2.22, src='br', ss=12.15, sp=0.75, cx=[(0, .49), (1, .48)], z=[(0, 1.0), (1, 1.07)], inn='none', pre=True),
    dict(t0=2.22, t1=3.48, src='cj', ss=26.05, sp=0.8, cx=.50, z=[(0, 1.02), (1, 1.08)], inn='soft', pre=True),
    dict(t0=3.48, t1=4.74, src='br', ss=38.6, sp=0.8, cx=[(0, .43), (1, .45)], z=[(0, 1.05), (1, 1.12)], inn='soft', pre=True),
    dict(t0=4.74, t1=5.38, src='pa', ss=0.55, sp=0.9, cx=.47, z=1.0, inn='cut', pre=True),
    dict(t0=5.38, t1=DROP, src='pa', ss=1.6, sp=0.55, cx=.47, cy=.42, z=[(0, 1.05), (1, 1.32)], inn='cut', pre=True),
    # ---- DROP: Shelby walking out of the fire
    dict(t0=B[0], t1=B[2], src='cj', ss=8.0, sp=1.0, cx=[(0, .47), (.5, .46), (1, .49)], inn='hit'),
    dict(t0=B[2], t1=B[3], src='pa', ss=6.25, cx=.45, inn='cut'),
    dict(t0=B[3], t1=B[4], src='cj', ss=10.0, cx=[(0, .54), (1, .55)], inn='cut'),
    dict(t0=B[4], t1=B[5], src='br', ss=16.6, cx=.45, inn='whip', dir=1),
    dict(t0=B[5], t1=B[6], src='cj', ss=12.0, cx=[(0, .655), (1, .66)], inn='cut'),
    dict(t0=B[6], t1=B[7], src='pa', ss=9.3, cx=.46, inn='glitch'),
    dict(t0=B[7], t1=B[8], src='cj', ss=20.6, cx=[(0, .57), (1, .53)], inn='cut'),
    dict(t0=B[8], t1=B[9], src='cj', ss=13.3, cx=[(0, .58), (1, .59)], inn='cut'),
    dict(t0=B[9], t1=B[10], src='br', ss=21.6, cx=[(0, .47), (1, .48)], inn='zoomin'),
    dict(t0=B[10], t1=B[11], src='cj', ss=16.2, cx=[(0, .53), (1, .52)], inn='cut'),
    dict(t0=B[11], t1=B[12], src='pa', ss=15.0, cx=.45, inn='whip', dir=-1),
    dict(t0=B[12], t1=B[13], src='cj', ss=41.6, cx=.49, inn='cut'),
    # ---- half-beat stutter
    dict(t0=B[13], t1=round(B[13] + P / 2, 3), src='br', ss=39.6, cx=.44, inn='cut'),
    dict(t0=round(B[13] + P / 2, 3), t1=B[14], src='cj', ss=9.0, cx=.52, inn='cut'),
    dict(t0=B[14], t1=round(B[14] + P / 2, 3), src='pa', ss=7.0, cx=.45, inn='cut'),
    dict(t0=round(B[14] + P / 2, 3), t1=B[15], src='cj', ss=23.0, cx=.47, inn='glitch'),
    # ---- held slow-mo ending with the title
    dict(t0=B[15], t1=TEND, src='cj', ss=16.75, sp=[(0, 1.0), (.07, .36), (1, .36)],
         cx=[(0, .49), (.5, .54), (1, .60)], z=[(0, 1.0), (1, 1.10)], inn='hit'),
]

CAPS = [
    dict(t0=0.35, t1=DROP, lines=['Tanár: „Aki kész', 'a dolgozattal,', 'mehet szünetre.”'], sizes=[74, 74, 74], y=1330),
    dict(t0=DROP, t1=B[13], lines=['Én 3 perc után:'], sizes=[112], y=1480, pop=0.22),
    dict(t0=B[16], t1=TEND, lines=['BY ORDER OF'], sizes=[104], y=1330, font='BebasNeue_400Regular.ttf', tracking=8, pop=0.25),
    dict(t0=B[17], t1=TEND, lines=['THE PEAKY'], sizes=[150], y=1450, font='BebasNeue_400Regular.ttf', tracking=10, pop=0.25),
    dict(t0=B[18], t1=TEND, lines=['BLINDERS'], sizes=[190], y=1600, font='BebasNeue_400Regular.ttf', tracking=12, pop=0.3),
]
FLASH = [(4.74, 0.30, 5), (5.38, 0.35, 5), (B[16], .25, 5), (B[17], .25, 5), (B[18], .45, 7)]
PULSE = [(B[i], 0.025) for i in range(16, 23)]
LEAK = [(DROP + 0.05, 0.55, (255, 120, 30)), (B[9], 0.4, (255, 150, 60)), (B[15] + 0.1, 0.7, (255, 110, 20))]
GLITCH = []
SHAKE = [(B[18], 14, 0.25)]
GRADE = dict(
    pre=dict(sat=0.55, con=1.16, lift=(0, .02, .04), gain=(.86, .93, 1.0), bright=0.85),
    main=dict(sat=1.06, con=1.16, lift=(0, .022, .035), gain=(1.05, 1.0, .93), bright=1.0),
    vig=0.38)
FADEIN = 0.3
FADEOUT = 0.35
# audio
SFX = [('whoosh', DROP - 0.47, 0.85), ('impact', DROP - 0.02, 0.95), ('boom', DROP - 0.01, 0.8),
       ('riser', DROP - 1.25, 0.35), ('impact', B[15] - 0.02, 0.55), ('whoosh', B[15] - 0.48, 0.45),
       ('impact', B[18] - 0.02, 0.45)]
MFADEIN = 0.2
MFADEOUT = 0.5
