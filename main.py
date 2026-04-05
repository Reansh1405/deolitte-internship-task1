# import the necessary modules and libraries
import json, unittest, datetime, os

# FIX: Ensure correct file path in VS Code
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE_DIR, "data-1.json"), "r", encoding="utf-8") as f:
    jsonData1 = json.load(f)

with open(os.path.join(BASE_DIR, "data-2.json"), "r", encoding="utf-8") as f:
    jsonData2 = json.load(f)

with open(os.path.join(BASE_DIR, "data-result.json"), "r", encoding="utf-8") as f:
    jsonExpectedResult = json.load(f)


# convert json data from format 1 to the expected format
def convertFromFormat1(jsonObject):

    locationParts = jsonObject["location"].split("/")

    return {
        'deviceID': jsonObject['deviceID'],
        'deviceType': jsonObject['deviceType'],
        'timestamp': jsonObject['timestamp'],
        'location': {
            'country': locationParts[0],
            'city': locationParts[1],
            'area': locationParts[2],
            'factory': locationParts[3],
            'section': locationParts[4]
        },
        'data': {
            'status': jsonObject['operationStatus'],
            'temperature': jsonObject['temp']
        }
    }


# convert json data from format 2 to the expected format
def convertFromFormat2(jsonObject):

    # FIX: Use int instead of round
    dt = datetime.datetime.strptime(
        jsonObject['timestamp'], '%Y-%m-%dT%H:%M:%S.%fZ'
    )
    timestamp = int((dt - datetime.datetime(1970, 1, 1)).total_seconds() * 1000)

    return {
        'deviceID': jsonObject['device']['id'],
        'deviceType': jsonObject['device']['type'],
        'timestamp': timestamp,
        'location': {
            'country': jsonObject['country'],
            'city': jsonObject['city'],
            'area': jsonObject['area'],
            'factory': jsonObject['factory'],
            'section': jsonObject['section']
        },
        'data': {
            'status': jsonObject['data']['status'],
            'temperature': jsonObject['data']['temperature']
        }
    }


def main(jsonObject):

    if jsonObject.get('device') is None:
        return convertFromFormat1(jsonObject)
    else:
        return convertFromFormat2(jsonObject)


# Test cases using unittest module
class TestSolution(unittest.TestCase):

    def test_sanity(self):
        result = json.loads(json.dumps(jsonExpectedResult))
        self.assertEqual(result, jsonExpectedResult)

    def test_dataType1(self):
        result = main(jsonData1)
        self.assertEqual(result, jsonExpectedResult)

    def test_dataType2(self):
        result = main(jsonData2)
        self.assertEqual(result, jsonExpectedResult)


if __name__ == '__main__':
    unittest.main()