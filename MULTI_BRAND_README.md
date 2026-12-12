# Multi-Brand Heat Pump Monitor

Detta projekt stöder nu flera värmepumpmärken med en provider-baserad arkitektur.

## Märken som stöds

- **Thermia Diplomat** - Bergvärmepumpar
- **IVT Greenline** (Rego 600/637) - Bergvärmepumpar
- **NIBE Fighter/Supreme** (F/S-series) - Bergvärmepumpar

## Arkitektur

### Provider-baserad design

Projektet använder en provider-baserad arkitektur för att stödja flera märken:

```
providers/
├── base.py                    # Abstract provider base class
├── __init__.py               # Provider factory
├── thermia/
│   ├── provider.py           # Thermia-specific implementation
│   ├── registers.py          # Thermia register definitions
│   ├── alarms.py             # Thermia alarm codes
│   └── schema.yaml           # Thermia live system schema
├── ivt/
│   ├── provider.py           # IVT-specific implementation, picks controller
│   ├── rego600/              # Rego 600/637 (default)
│   │   ├── __init__.py       # Controller config (alarm/runtime/aux registers)
│   │   ├── registers.py      # Register definitions
│   │   ├── alarms.py         # Alarm codes
│   │   └── schema.yaml       # Live system schema
│   └── rego1000/             # Rego 1000 / Bosch Pro Control 500
│       ├── __init__.py
│       ├── registers.py
│       ├── alarms.py
│       └── schema.yaml
└── nibe/
    ├── provider.py           # NIBE-specific implementation
    ├── registers.py          # NIBE register definitions (F/S-series)
    ├── alarms.py             # NIBE alarm codes
    └── schema.yaml           # NIBE live system schema
```

### Hybrid Dashboard

Dashboarden använder en **hybrid approach**:

- **Gemensamma komponenter** (alla märken):
  - Temperaturkort (radiator, outdoor, brine)
  - Status (kompressor, pumpar)
  - Larmsektion (märkesspecifika koder)
  - KPI-kort (COP, drift%)
  - Grafer (temperatur, prestanda)
  - Varmvattencykler
  - Sankey energiflöde
  - Systemschema

- **Märkesspecifika komponenter**:
  - **Thermia**:
    - Pumpvarvtal (cirkulationspump, köldbärarpump)
    - Driftläge (Auto, Normal, etc.)
    - Effektmätning (aktuell + ackumulerad)
    - Tryckrörstemperatur
    - Kyla (temperatur + börvärde)
  - **IVT**:
    - Intern värmebärare (framledning, retur)
    - Varmvatten dual sensorer (Tank 1, Tank 2)
    - Hetgas temperatur
    - Tillsatssteg (Steg 1, Steg 2, Total %)
    - Runtime split (uppvärmning, varmvatten)
    - Speciallägen (semester, sommar)
  - **NIBE**:
    - Gradminuter (DM) - NIBE värmereglering (8255, 8105)
    - Varmvattenprogram (Eco/Normal/Luxury/Smart)
    - Kompressor hastighet (variabel, %)
    - Hetgas temperatur (BT14/BT18)
    - Intern värmebärare (BT2 framledning, BT3 retur)
    - Energiuppdelning (total, varmvatten, ventilation)
    - Värmekurva inställningar (2205, 2207)
    - Pumpstatus (intern cirkulationspump, köldbärarpump)
    - 3-fas strömförbrukning (L1+L2+L3)
    - Poolläge (on/off)

## Konfiguration

### Välj märke i config.yaml

```yaml
# Heat Pump Brand Configuration
# Select your heat pump brand: 'thermia', 'ivt', or 'nibe'
brand: thermia

# Controller variant (IVT only): 'rego600' (default) or 'rego1000'
# controller: rego1000
```

### Environment Variable (alternativ)

```bash
export HEATPUMP_BRAND=ivt  # eller 'thermia', 'nibe'
```

## Gateway & Data Collection

Alla märken använder **samma H66 gateway** och HTTP API:

- Gateway: **H66** (Husdata)
- Data source: HTTP API (`/api/alldata`)
- Polling interval: Konfigurerbart (default 30s)
- InfluxDB: Samma databas för alla märken

**Note**: MQTT-baserad datainsamling har ersatts med HTTP API för bättre
timestamp-synkronisering och enklare arkitektur.

## Register-definitioner

### Gemensamma register (båda märken)

| Register | Thermia | IVT | Beskrivning |
|----------|---------|-----|-------------|
| 0001 | ✓ | ✓ | Radiator return |
| 0002 | ✓ | ✓ | Radiator forward |
| 0005 | ✓ | ✓ | Brine in/Evaporator |
| 0006 | ✓ | ✓ | Brine out/Condenser |
| 0007 | ✓ | ✓ | Outdoor temp |
| 0008 | ✓ | ✓ | Indoor temp |
| 0009 | ✓ | ✓ | Hot water top |
| 1A01 | ✓ | ✓ | Compressor status |
| 1A04 | ✓ | ✓ | Brine pump status |
| 1A06 | ✓ | ✓ | Radiator pump status |
| 1A07 | ✓ | ✓ | Switch valve |
| 3104 | ✓ | ✓ | Additional heat % |
| 0107 | ✓ | ✓ | Heating setpoint |

### Thermia-specifika register

| Register | Beskrivning |
|----------|-------------|
| 0012 | Pressure tube temp |
| 0013 | Cooling temp |
| 2201 | Operating mode |
| 3109 | Circulation pump speed (%) |
| 3110 | Brine pump speed (%) |
| 2A91 | **Alarm code** |
| 6C60 | Compressor runtime (total) |
| 6C63 | Aux 3kW runtime |
| 6C64 | Hot water runtime |
| 6C66 | Aux 6kW runtime |
| CFAA | Power consumption (W) |
| 5FAB | Energy accumulated (kWh) |

### NIBE-specifika register (EB100 Controller)

| Register | Beskrivning |
|----------|-------------|
| 0002 | Radiator return (BT61) |
| 0003 | Heat carrier return (BT3) |
| 0004 | Heat carrier forward (BT2) |
| 000B | Hot gas temp (LW-BT14, EW-BT18) |
| 000C | Suction gas (BT17) |
| 000D | Liquid flow (l/min) |
| 000F | Air intake (EW pumps only) |
| 0010 | Air outlet (EW pumps only) |
| 0011 | Pool temp |
| 0020-0022 | Heat circuit 2 (if installed) |
| 0106 | Room temp setpoint (current) |
| 0107 | Heating setpoint |
| 2201 | Operating mode (0=Auto, 1=Manual, 2=Only add heat) |
| 2204 | Room sensor influence |
| 2205 | Heat curve circuit 1 |
| 2207 | Heat curve offset circuit 1 |
| 2213 | Warm Water program (0=Eco, 1=Normal, 2=Luxury, 4=Smart) |
| 2218 | Pool mode (0=off, 1=On) |
| 8255 | Degree minutes - compressor |
| 8105 | Degree minutes - integral |
| 9226 | Max additional heat (kW limit) |
| 1A01 | Compressor status (0=Off, 1=On) |
| 1A04 | Brine pump status (LW pumps only) |
| 1A05 | Internal circulation pump status |
| 1A07 | Switch valve 1 (0=Radiator, 1=Hot Water) |
| 1A0C | Heating cable (AW pumps only) |
| 9108 | Compressor speed (%) |
| 3104 | Additional heat (%) |
| 9124 | Additional heat (kW) |
| 4101-4103 | Load L1-L3 (A) |
| 5C51 | Total supplied energy (kWh) |
| 5C53 | Hotwater energy (kWh) |
| 5C65 | Ventilation energy (kWh) |
| **2A20** | **Alarm code** |

### IVT-specifika register

| Register | Beskrivning |
|----------|-------------|
| 0003 | Heat carrier return (intern) |
| 0004 | Heat carrier forward (intern) |
| 000A | Warm water 2 / Mid (extern tank) |
| 000B | Hot gas / Compressor temp |
| 0111 | Warm water setpoint |
| 1A02 | Add heat step 1 (3kW) |
| 1A03 | Add heat step 2 (6kW) |
| 1A05 | Pump heat circuit |
| 2205 | Heat curve level |
| 0207 | Heat curve parallel |
| 020B | Warm water difference |
| 7209 | Extra warm water timer |
| 2210 | Holiday mode |
| 020A | Summer mode temp |
| **BA91** | **Alarm code** (OBS: olika från Thermia!) |
| 6C55 | Compressor runtime - heating |
| 6C56 | Compressor runtime - hotwater |
| 6C58 | Aux runtime - heating |
| 6C59 | Aux runtime - hotwater |

### Viktiga skillnader

#### Larmkoder
- **Thermia**: Register `2A91`, koder 10-80 (HP, LP, MP, etc.)
- **IVT**: Register `BA91`, koder 1-23 (Sensor GT1-GT11, etc.)
- **NIBE**: Register `2A20`, koder 0-255 (Sensor BT1-BT50, kompressor, flöde, etc.)

#### Runtime counters
- **Thermia**: Total runtime (heating + hotwater combined)
- **IVT**: Uppdelat på heating/hotwater separat

#### Tillsatsvärme
- **Thermia**: Procent (3104, 0-100%)
- **IVT**: Procent (3104) + Steg (1A02, 1A03)

## Lägg till nytt märke

Tack vare auto-discovery behöver du **inte ändra någon befintlig kod** för att lägga till ett nytt märke!

### Steg för nytt märke (t.ex. Bosch):

1. **Skapa provider-struktur**:
   ```
   providers/bosch/
   ├── __init__.py           # Tom fil eller exports
   ├── provider.py           # Måste ha BoschProvider-klass
   ├── registers.py          # Register-definitioner
   └── alarms.py             # Larmkoder
   ```

2. **Implementera provider** (provider.py):
   ```python
   from providers.base import HeatPumpProvider
   from .registers import BOSCH_REGISTERS
   from .alarms import BOSCH_ALARM_CODES

   class BoschProvider(HeatPumpProvider):
       def get_brand_name(self) -> str:
           return "bosch"

       def get_display_name(self) -> str:
           return "Bosch Compress"

       def get_registers(self):
           return BOSCH_REGISTERS

       def get_alarm_codes(self):
           return BOSCH_ALARM_CODES

       def get_alarm_register_id(self) -> str:
           return "XXXX"  # Bosch alarm register

       def get_dashboard_title(self) -> str:
           return "Bosch Heat Pump Monitor"

       def get_runtime_register_ids(self):
           return {'compressor': 'YYYY', ...}

       def get_auxiliary_heat_config(self):
           return {'type': 'percentage', 'register': 'ZZZZ', ...}
   ```

3. **Skapa registers.py**:
   ```python
   BOSCH_REGISTERS = {
       '0001': {
           'name': 'radiator_return',
           'unit': '°C',
           'type': 'temperature',
           'description': 'Radiator return'
       },
       # ... alla register med 'type' fält
   }

   def get_registers():
       return BOSCH_REGISTERS
   ```

4. **Skapa alarms.py**:
   ```python
   BOSCH_ALARM_CODES = {
       0: "Inget larm",
       1: "Sensor fel",
       # ...
   }

   def get_alarm_codes():
       return BOSCH_ALARM_CODES
   ```

5. **Använd i config.yaml**:
   ```yaml
   brand: bosch
   ```

**Klart!** Factory auto-discoverar din nya provider.

### Viktigt för register-definitioner

Varje register **måste** ha ett `type` fält för korrekt datahantering:

| Type | Beskrivning | Divideras med 10? |
|------|-------------|-------------------|
| `temperature` | Temperatursensorer | Ja |
| `percentage` | Procentvärden | Ja |
| `status` | On/Off (0/1) | Nej |
| `alarm` | Larmkoder | Nej |
| `runtime` | Drifttimmar | Nej |
| `power` | Effekt (W/kW) | Nej |
| `energy` | Energi (kWh) | Nej |
| `setting` | Inställningar | Nej |
| `current` | Ström (A) | Nej |

### Metrikroller (get_metric_roles)

Livevy, grafer, mobilvy och dygnsstatistik läser metriker via **roller** och inte via
märkesspecifika namn. Providern talar om vilket av sina metriknamn som spelar vilken roll
(`None` = finns inte). Standard finns i `HeatPumpProvider.DEFAULT_METRIC_ROLES`, och providern
anger bara avvikelser i `get_metric_role_overrides()`:

| Roll | Thermia | IVT Rego 600 | IVT Rego 1000 | NIBE |
|------|---------|--------------|---------------|------|
| `hot_water_top` | hot_water_top | hot_water_top | hot_water_top | warm_water_top |
| `radiator_forward` | radiator_forward | radiator_forward (GT4) | radiator_forward (T1) | heat_carrier_forward |
| `radiator_return` | radiator_return | radiator_return (GT1) | heat_carrier_return (T9) | radiator_return |
| `hot_gas` | pressure_tube_temp | hot_gas_compressor | hot_gas_compressor | hot_gas_temp |
| `degree_minutes` | degree_minutes | - | - | degree_minutes_compressor |
| `internal_pump` | - | pump_heat_circuit | pump_heat_circuit | - |
| `alarm_code` | alarm_code | alarm_code (BA91, senast utlösta) | - | alarm_code |

`HeatPumpDataQuery` översätter roll till metrik i frågorna och lägger tillbaka resultatet under
rollnamnet. Andra namn går igenom oförändrade. Delar av gränssnittet som bara vissa providers
har (Integral-kortet, pillret Intern pump) visas utifrån rollerna.

`alarm_code_is_active()` anger om larmkoden är det aktiva larmet (standard) eller det senast
utlösta (IVT Rego 600). I det senare fallet avgör bara `alarm_status` om larm är aktivt.

En rollnyckel får inte vara samma som ett annat råmetriknamn hos samma provider.

### Driftstatus (som Info-skärmen på Rego 600)

Statusraden och live-schemat visar driftläge (VÄRMEDRIFT/VARMVATTENDRIFT/VILA/LARM) och
tillsatsläge (Endast kompressor, Kompressor + tillsats N %), framräknat ur kompressor,
växelventil och tillsats-%. Providern kan lägga till en regleringsrad via `get_regulation_line()`:

- IVT Rego 600: `Stopptemp Rad` = GT1-börvärde (0107) + kopplingsdiff/2. Diffen (meny 1.4,
  fabriksvärde 5) går inte att läsa via H66 och ställs vid behov med
  `operation.heating_switch_diff` i config.yaml. I varmvattendrift visas VV-stopptemp (0208).
- IVT Rego 1000: `Stopptemp T1` från H66 custom register 338E (plats 0D03) när kompressorn går.
  När den står visas `Starttemp T1` = 2 x börvärde - stopptemp, eftersom samma (rörliga)
  kopplingsdifferens gäller åt båda hållen. Utan 0D03 visas T1 mot börvärdet (0107).
  I varmvattendrift T3 mot 0111.

Tillskotts-timern ("El spets om N min", meny 6.2 på Rego 600) visas inte. På Rego 1000 räknar
TILLSKOTT_START_TIMER (custom register 3ABA) inte ned och kan inte användas.

### Live systemschema (schema.yaml)

Live-vyn ritas som SVG från `providers/<brand>/schema.yaml`. Inga bilder behövs:
nytt märke eller annan pumpmodell = ny YAML-fil. Dashboarden monterar `providers/`,
så ändringar syns direkt vid omladdning av sidan.

#### Editor

Öppna `/schema-editor` (pennan i schema-kortet). Editorn använder samma renderare som
live-vyn och visar live-värden från databasen.

- Klicka för att välja, dra för att flytta (snäpper 5 px, Shift = fritt), piltangenter 1 px (Shift 10 px)
- Valt rör visar handtag för varje punkt; punkter läggs till/tas bort i panelen
- Vald komponent har en liten fyrkant för storlek (Shift = behåll proportioner); rörbredd i panelen eller under Layout
- Klick i `Register`, `Aktiv när` eller `Flöde när` öppnar en lista med alla register, beskrivning och
  live-värde (register med värde överst). Skriv för att filtrera, piltangenter + Enter eller klick för att välja
- `Aktiv när` / `Flöde när` byggs med en rad per villkor: register, jämförelse (är på, större än,
  mindre än, lika med, inte lika med) och värde. Flera rader kombineras med "alla" eller "något".
  Varje rad visar registrets beskrivning och om villkoret stämmer just nu. `JSON` växlar till fritext.
- Villkoren läser register från värmepumpen, inte andra objekt. Växelventilen och tanken följer t.ex.
  båda registret `switch_valve_status` (0 = radiator, 1 = varmvatten).
- `name` är ett valfritt namn som bara syns i editorn
- `Kopiera från` hämtar ett annat märkes layout som startpunkt
- `Visa allt aktivt` tänder alla animationer
- Ctrl+Z ångra, Ctrl+D duplicera, Delete ta bort, Esc avmarkera
- `Spara` skriver `providers/<brand>/schema.yaml` (kräver att `providers/` är monterad
  skrivbar, se `docker-compose.yml`), `Ladda ner` och `Kopiera YAML` ger filen utan att spara

Filen skrivs om med en rad per rör/komponent, egna kommentarer i filen försvinner vid sparning.

Lägg till `?grid=1` i URL:en för att få ett rutnät med koordinater (muspekarens
position visas nere till höger) när du placerar delar.

```yaml
viewbox: [800, 450]
pipes:
  - { medium: hot, points: [[315, 262], [585, 250]], flow: radiator_pump_status }
components:
  - { type: pump, x: 400, y: 330, active: radiator_pump_status }
  - { type: sensor, x: 510, y: 250, label: Framledning, value: radiator_forward, unit: "°C" }
```

| Typ | Position | Fält |
|-----|----------|------|
| `cabinet` | x,y = övre vänstra hörnet, w,h | - |
| `display` | x,y,w,h | `rows: [{label, value, unit, decimals}]` |
| `heater` | x,y,w,h | `steps: [{label, active}]` |
| `tank` | x,y,w,h | `label, value, unit, active` |
| `radiator` | x,y,w,h | `active` |
| `pump`, `compressor` | x,y = mitten, `r` | `active` |
| `valve3` | x,y = mitten, `size` | `active` (pil uppåt = varmvatten, annars höger) |
| `expansion` | x,y = mitten, `size` | - |
| `sensor` | x,y = mitten, `w,h` | `label, value, unit, decimals` |
| `label` | x,y, `size` (textstorlek) | `text` |

Rör (`pipes`): `points` är en lista med koordinater i flödesriktningen, `medium` är
`brine_in`, `brine_out`, `cold`, `hot` eller `return` (färger i `dashboard.css`, `--sch-*`),
och `flow` styr den animerade flödeslinjen. Rörbredd sätts för alla rör med
`pipe_width` på toppnivå (standard 14) eller per rör med `width`.

`value` och nycklar i villkor är registernamn från `registers.py` (`name`-fältet).
Villkor (`active`, `flow`) kan vara:

- `compressor_status` - på när värdet > 0
- `{ key: switch_valve_status, gt: 0 }` - även `lt`, `eq`, `ne`
- `{ all: [villkor, ...] }` / `{ any: [villkor, ...] }`

## Körning

### Byt märke

1. Stoppa services:
   ```bash
   docker-compose down
   ```

2. Ändra `brand` (och för IVT `controller`) i `config.yaml`, eller välj märke och styrenhet
   under Inställningar i dashboarden:
   ```yaml
   brand: ivt  # eller 'thermia', 'nibe'
   controller: rego1000  # endast IVT: 'rego600' (standard) eller 'rego1000'
   ```

3. Starta services:
   ```bash
   docker-compose up -d
   ```

### Loggar

```bash
# Collector logs
docker-compose logs -f collector

# Dashboard logs
docker-compose logs -f dashboard
```

Du bör se:
```
collector  | Loaded provider for brand: IVT Greenline
collector  | Monitoring 45 registers
dashboard  | Data query initialized for IVT Greenline
dashboard  | 🔥 Startar IVT Greenline Dashboard...
```

## Testing

### Thermia
```bash
# Set brand in config
brand: thermia

# Restart
docker-compose restart collector dashboard

# Verify
docker-compose logs collector | grep "Loaded provider"
# Should show: "Loaded provider for brand: Thermia Diplomat"
```

### IVT
```bash
# Set brand in config
brand: ivt
controller: rego600   # or rego1000

# Restart
docker-compose restart collector dashboard

# Verify
docker-compose logs collector | grep "Loaded provider"
# Should show: "Loaded provider for brand: IVT Greenline" (rego600)
#          or: "Loaded provider for brand: IVT Rego 1000" (rego1000)
```

### NIBE
```bash
# Set brand in config
brand: nibe

# Restart
docker-compose restart collector dashboard

# Verify
docker-compose logs collector | grep "Loaded provider"
# Should show: "Loaded provider for brand: NIBE Fighter/Supreme"
```

## Dokumentation

### Thermia
- Registers: `providers/thermia/registers.py`
- Alarms: `providers/thermia/alarms.py`
- Provider: `providers/thermia/provider.py`
- Husdata docs: https://online.husdata.se/h-docs/C60.pdf

### IVT
- Provider: `providers/ivt/provider.py`
- Rego 600/637 (`controller: rego600`, default): `providers/ivt/rego600/`, docs `C00.pdf`
- Rego 1000 / Bosch Pro Control 500 (`controller: rego1000`): `providers/ivt/rego1000/`, docs `C30.pdf` (Husdata H66, 2025-11-14)
- Rego 1000 saknar larmkodsregister, larm visas endast via larmstatus (1A20)
- Ny styrenhet: skapa `providers/ivt/<namn>/` med `__init__.py` (CONTROLLER), `registers.py`, `alarms.py`, `schema.yaml` och lägg till den i `CONTROLLERS` i `providers/ivt/provider.py`

### NIBE
- Registers: `providers/nibe/registers.py`
- Alarms: `providers/nibe/alarms.py`
- Provider: `providers/nibe/provider.py`
- NIBE docs: `C40.pdf` ✅ **Verifierad!**
- Baserat på: NIBE EB100 Controller (Husdata H66, 2025-10-03)

## Felsökning

### "Unsupported brand" error
```
ValueError: Unsupported brand: 'typo'. Supported brands: 'thermia', 'ivt', 'nibe'
```
→ Kontrollera stavning i `config.yaml`

### "Failed to load provider"
```
Failed to load provider: ..., defaulting to Thermia
```
→ Provider-filen saknas eller innehåller fel, systemet fortsätter med Thermia

### Felaktiga larmkoder
→ Kontrollera att rätt `brand` är satt i config (Thermia/IVT har olika larmkoder)

### Register saknas
→ Vissa register är märkesspecifika. Kontrollera `providers/<brand>/registers.py`

## Framtida utökningar

- [x] NIBE Fighter/Supreme support (F/S-series) ✅ Verifierad med C40.pdf
- [ ] CTC EcoPart support
- [ ] Thermia Atlas support
- [ ] Write-support för alla märken (alarm reset, heater switch, mode change)
- [ ] Multi-pump support (flera pumpar samtidigt)

## Migration från gammal struktur

Om du uppgraderar från tidigare version:

1. **Registers flyttade**: Från `config.yaml` → `providers/<brand>/registers.py`
2. **Larmkoder flyttade**: Från `data_query.py` → `providers/<brand>/alarms.py`
3. **Config.yaml enklare**: Endast brand-val + InfluxDB/H66 settings
4. **Nya filer**: `providers/` katalog skapad
5. **Bakåtkompatibel**: Thermia fortsätter fungera som tidigare

## Support

För frågor och buggrapporter, se:
- GitHub Issues: [Repo URL]
- Husdata forum: https://online.husdata.se/
