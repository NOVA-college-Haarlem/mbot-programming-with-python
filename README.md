1. Download "mBlock PC version" vanaf https://mblock.cc/pages/downloads
2. Verbind de mBot via de bijgeleverde usb-kabel met je laptop
3. Zet de mBot aan
3. In mBlock klik op Connect om te verbinden via de usb-kabel
<!-- 4. In mBlock klik op Setting > Switch om te switchen van Scratch naar Python -->
4. In mBlock: update de firmware (geel vakje linksonder)
- `pip3 install pyserial`
- `pip3 install hidapi`
- `pip3 install bleak`

```
mkdir -p ~/Projects/mbot-test
cd ~/Projects/mbot-test
curl -L -o mBot.py https://raw.githubusercontent.com/xeecos/python-for-mbot/refs/heads/master/lib/mBot.py
```

Op Windows werkt dit Bluetooth-kaartje wél direct als seriële poort! Studenten klikken op Windows op Bluetooth-apparaat toevoegen -> kiezen Makeblock -> en Windows wijst er automatisch een COM-poort (bijv. COM6) aan toe die meteen werkt met bot.startWithSerial("COM6").