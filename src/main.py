#Evan Wiggins
#Pi Pico h reaction time 2 player game

from machine import Pin, PWM
import time, random

startB = Pin(11, Pin.IN, Pin.PULL_UP)
P1 = Pin(9, Pin.IN, Pin.PULL_UP)
P2 = Pin(10, Pin.IN, Pin.PULL_UP)


blue = Pin(13, Pin.OUT, value=0)   # pin 17, blue
amber = Pin(14, Pin.OUT, value=0)   # pin 19, yellow
green = Pin(15, Pin.OUT, value=0)   # pin 20, green

bz = PWM(Pin(12))   #Piezo Speaker

rounds = 0
P1Best = None
P2Best = None
p1Wins = 0
p2Wins = 0

C5 = 523
D5 = 587
E5 = 659
G5 = 784
A5 = 880
C6 = 1047

# Upbeat celebration fanfare: (Frequency, Duration in seconds)
# Total runtime = exactly 3.0 seconds
melody = [
    (C5, 0.15), (0, 0.05),   # Da-
    (E5, 0.15), (0, 0.05),   # -da-
    (G5, 0.15), (0, 0.05),   # -da-
    (C6, 0.45), (0, 0.15),   # DAAA!
    (A5, 0.20), (0, 0.05),   # Da-
    (G5, 0.20), (0, 0.10),   # -da...
    (C6, 1.25)               # DAAAAAAAA!
]

def play_celebration():
    for freq, duration in melody:
        if freq == 0:
            # Silence/pause between notes
            bz.duty_u16(0)
        else:
            bz.freq(freq)
            # 32768 is a 50% duty cycle (loudest/clearest tone for piezos)
            bz.duty_u16(32768)
        
        time.sleep(duration)
    
    bz.duty_u16(0)


def pressed(btn):
    return btn.value() == 0
    

def waitTime():
    return random.randint(1000, 5000)

def Off(a, b, g, bz):
    a.value(0)
    b.value(0)
    g.value(0)
    bz.duty_u16(0)
    
def beep(freq, ms):
    bz.freq(freq)
    bz.duty_u16(32768)
    time.sleep_ms(ms)
    bz.duty_u16(0)

while True:
    Off(amber, blue, green, bz)
    if pressed(startB):
        p1Time = None
        p2Time = None
        
        #Runners Take Your Mark
        blue.value(1)
        total = 3000
        start = time.ticks_ms()
        for t in (total // 4, 2 * total // 4, 3 * total // 4):
            while time.ticks_diff(time.ticks_ms(), start) < t:
                pass
            beep(1000, 300)
        while time.ticks_diff(time.ticks_ms(), start) < total:
            pass
        blue.value(0)
               
        #Set
        amber.value(1)
        delay = waitTime()
        start = time.ticks_ms()
        falseStart = False
        while time.ticks_diff(time.ticks_ms(), start) < delay:
            if pressed(P1):
                print("False Start on Player 1")
                falseStart = True
                p2Wins +=1
                break
            elif pressed(P2):
                print("False Start on Player 2")
                falseStart = True
                p1Wins +=1
                break
        amber.value(0)
        if falseStart:
            beep(200, 500)      # low "fail" tone
            time.sleep_ms(1000)
            continue            # skip to the next round        
        #Go
        green.value(1)
        bz.freq(1500)
        bz.duty_u16(32768)
        start = time.ticks_ms()

        #On time clicks
        while p1Time is None or p2Time is None:
            now = time.ticks_diff(time.ticks_ms(), start)
            if now >= 200:
                bz.duty_u16(0)
            if p1Time is None and pressed(P1):
                p1Time = now
            if p2Time is None and pressed(P2):
                p2Time = now
            if now > 3000:          # give up after 3 seconds
                break

        green.value(0)

        #Winner
        if p1Time is None and p2Time is None:
            print("Nobody pressed")
        elif p2Time is None:
            print("Player 1 wins!", p1Time, "ms")
            blue.value(1)
        elif p1Time is None:
            print("Player 2 wins!", p2Time, "ms")
            amber.value(1)
        elif p1Time < p2Time:
            print("Player 1 wins!", p1Time, "ms vs", p2Time, "ms")
            blue.value(1)
        elif p2Time < p1Time:
            print("Player 2 wins!", p2Time, "ms vs", p1Time, "ms")
            amber.value(1)
        else:
            print("Tie!", p1Time, "ms")
            blue.value(1)
            amber.value(1)
        if p1Time is not None and (P1Best is None or p1Time < P1Best):
            P1Best, old = p1Time, P1Best
            if old is None:
                print("P1 New PB {} ms".format(P1Best))
            else:
                print("P1 New PB {} ms (old {} ms, -{} ms)".format(P1Best, old, old - P1Best))
        if p2Time is not None and (P2Best is None or p2Time < P2Best):
            P2Best, old = p2Time, P2Best
            if old is None:
                print("P2 New PB {} ms".format(P2Best))
            else:
                print("P2 New PB {} ms (old {} ms, -{} ms)".format(P2Best, old, old - P2Best))
        rounds += 1
        print ("Round: ", rounds)
        print("Wins  P1:", p1Wins, " P2:", p2Wins)
        if p1Time is not None or p2Time is not None:
            play_celebration()
        time.sleep_ms(2000)
        