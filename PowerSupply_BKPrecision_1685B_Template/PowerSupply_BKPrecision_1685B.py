#Power_Supply_BKPrecision_1685B.py
# Virtual COM Drivers: https://www.bkprecision.com/products/power-supplies/1685B

import pyvisa
from time import sleep
from pyvisa.constants import Parity, StopBits, ControlFlow

idn = 'OK'

def find_PS1():
    global rm, PS1
    rm = pyvisa.ResourceManager()
    resources = rm.list_resources()
    # print(resources)
    for res in resources:
        try:
            PS1 = rm.open_resource(res)
            # Only configure if it's a serial device (ASRL = serial port)
            if "ASRL" not in res:
                PS1.close()
                continue

            PS1.baud_rate = 9600
            PS1.data_bits = 8
            PS1.stop_bits = StopBits.one
            PS1.parity = Parity.none
            PS1.flow_control = ControlFlow.none
            PS1.timeout = 2000
            PS1.write_termination = '\r'
            PS1.read_termination = '\r'

            # time.sleep(2)  # Allow Arduino reset
            response = PS1.query('VOLT050')
            # print("Searching for PS1 " + response)

            if response.strip() == idn:
                print("Found PS1 = " + response)
                # PS1.close()
                print(res)
                return res # 🎯 Return the VISA address if match

        except Exception as e:
            pass
    return None  # ❌ Not found

find_PS1()


def set_PS1_Voltage(volt):  # 050 = 5.0 volts
    global PS1
    print(volt)



    response = PS1.query(f'VOLT{volt}')
    print(f'PS1 VOLT{volt} =', response)
    # PS1.close()

# sleep(10)
# set_PS1_Voltage('350')