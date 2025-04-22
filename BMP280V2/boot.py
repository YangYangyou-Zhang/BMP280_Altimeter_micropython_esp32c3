# This file is executed on every boot (including wake-boot from deepsleep)
#import esp
#esp.osdebug(None)
#import webrepl
#webrepl.start()
def hotlink(name='wifiname',pd='12345678'):
    try:
        import network
        hot = network.WLAN(network.AP_IF)
        hot.active(True)
        hot.config(essid=name)
        hot.config(authmode=3, password=pd)
    except:
        print('hotlink has fall')
hotlink("ESP")
import webrepl
webrepl.start(8266,"12345678")