#include <DHT.h>

#define LDR_PIN A0
#define TCRT_PIN A1

#define DHTPIN 8
#define DHTTYPE DHT11

DHT dht(DHTPIN, DHTTYPE);

void setup() {
  Serial.begin(9600);
  dht.begin();
}

void loop() {
  int ldr = analogRead(LDR_PIN);
  int tcrt = analogRead(TCRT_PIN);

  float h = dht.readHumidity();
  float t = dht.readTemperature();

  if (isnan(h) || isnan(t)) {
    Serial.println("Error-DHT11");
  } else {
    Serial.print(ldr);
    Serial.print(",");
    Serial.print(t);
    Serial.print(",");
    Serial.print(h);
    Serial.print(",");
    Serial.println(tcrt);
  }

  delay(200);
}
