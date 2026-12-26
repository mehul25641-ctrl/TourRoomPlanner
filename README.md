# TourRoomPlanner

Allocate a group of travelers among available room capacities, minimizing room cost and then unused beds.

## Getting started
Python 3.10+; no third-party dependencies. From the repository directory:

```sh
python -m tourroomplanner examples/demo.json
python -m unittest discover -s tests -v
```

The included example is synthetic. Replace it locally with your own file.

## Limitations
Uses pooled room capacities, not family grouping, accessibility, gender, tax, meals or live availability. Confirm hotel restrictions and actual quote separately. Rates are demonstration values, not live quotes.

## ગુજરાતી
ગ્રુપના સભ્યો માટે ઉપલબ્ધ રૂમનો સૌથી ઓછા ખર્ચનો સંયોજન શોધે છે. વાસ્તવિક હોટેલ બુકિંગ કરતું નથી.

## Contributions
Bug reports, test cases and documentation improvements are welcome. Please use
synthetic examples and never submit personal records, API keys, client data,
or confidential workplace material.

MIT License.
