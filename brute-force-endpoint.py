import time
import telnetlib

class Me:
    arr = []
    telnet_session = ''
    host = ''
    def __init__(self, input_file_name, input_host):
        with open(input_file_name) as file:
            for line in file:
                self.arr.append(line)
        self.telnet_session = telnetlib.Telnet(input_host, 8000)
        self.host = input_host

    def send_message(self, message):
        self.telnet_session.write((message + '\n').encode())

    def reset_prompt(self):
        self.telnet_session.close()
        self.telnet_session = telnetlib.Telnet(self.host, 8000)
        # Reset the prompt to have a fresh session with a single `admin` request before adding password.
        # self.telnet_session.write(b'admin\n')
        time.sleep(.05)

    def read_response(self, word_to_check):
        response = self.telnet_session.read_eager()
        if 'not defined' not in response.decode() and '$' not in response.decode():
            print('found: ' + word_to_check)

    def run(self):
        print('running')
        for line_number, try_word in enumerate(self.arr):
            self.send_message(try_word)
            time.sleep(.05)
            if line_number % 100 == 0:
                print(str(line_number) + '/' + str(len(self.arr)))
            self.read_response(try_word)
            self.reset_prompt()
        print('ran')

file = input('gimmee a file: ')
host = input('gimmee a host: ')
s = Me(file, host)
s.run()
