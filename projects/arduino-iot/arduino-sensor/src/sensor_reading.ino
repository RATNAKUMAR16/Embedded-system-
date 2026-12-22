const int SENSOR_PIN = A0;
const long SERIAL_BAUD = 9600;
const float ADC_REFERENCE_V = 5.0;
const int ADC_MAX = 1023;

void setup() {
  Serial.begin(SERIAL_BAUD);
  Serial.println("time_ms,raw,voltage_v");
}

void loop() {
  const int raw = analogRead(SENSOR_PIN);
  const float voltage = (static_cast<float>(raw) / ADC_MAX) * ADC_REFERENCE_V;
  Serial.print(millis());
  Serial.print(',');
  Serial.print(raw);
  Serial.print(',');
  Serial.println(voltage, 4);
  delay(1000);
}
