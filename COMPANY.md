# Swift Parcel

An established Bahraini delivery company. We carry parcels from online shops to their customers,
Sunday to Thursday, from our hub in Sitra and depots in Manama, Muharraq and Riffa.

## The operations app

Shops' systems send us their jobs through the API. Dispatch watches the open jobs and gives them
to drivers; customer service searches them when a customer calls. Every job carries our delivery
promise (the SLA): the shops judge us by how many jobs arrive on time, and our contracts with them
pay a credit for every late job. So "late" must be right.

## The team

- Huda Al-Sayed, engineering manager
- Ravi Menon, senior engineer
- Fatema Jassim, QA engineer
- Maryam Al-Doseri, product manager, the voice of customer service, operations and the shops
- Peter Lindqvist, people and operations

## How we work

- Every change keeps what already works working: the shops' systems call this API all day.
- Times: UTC in the database, Bahrain time (UTC+3) for people.
- Money in whole fils, shown as BHD with 3 decimals.
- Requests from a shop or from operations come through Maryam.
