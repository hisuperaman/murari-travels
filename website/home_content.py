from decimal import Decimal
from typing import NamedTuple


class Package(NamedTuple):
	name: str
	places: str
	nights: int
	days: int
	price: Decimal
	image: str
	image_alt: str
	highlights: list[str]


class Review(NamedTuple):
	quote: str
	name: str
	trip: str = ''


INDIA_PACKAGES = [
	Package(
		'Manali short break', 'Manali 2N', 2, 3, Decimal('6599'),
		'website/images/manali.webp', 'River running through pine forest below snow peaks',
		['Volvo tickets', 'Breakfast and dinner', 'Cab for sightseeing'],
	),
	Package(
		'Shimla and Manali', 'Shimla 2N, Manali 3N', 5, 6, Decimal('6800'),
		'website/images/shimla.webp', 'Shimla lit up at dusk, with the church on the ridge',
		['3 star hotels', 'Breakfast and dinner', 'Pickup from Delhi'],
	),
	Package(
		'Grand Himachal tour', 'Shimla 2N, Manali 3N, Dharamshala 1N, Dalhousie 2N, Amritsar 1N', 9, 10, Decimal('14999'),
		'website/images/himachal.webp', 'Trekkers walking down a snowy Himalayan ridge',
		['Pickup from Delhi', 'Solang Valley', 'Khajjiar meadow'],
	),
	Package(
		'Delhi and Agra', 'Agra 1N, Delhi 1N', 2, 3, Decimal('9999'),
		'website/images/agra.webp', 'Taj Mahal reflected in its long pool at sunrise',
		['Private car', 'Breakfast and dinner', 'Tolls and GST'],
	),
	Package(
		'Goa beach holiday', 'Goa 4N', 4, 5, Decimal('11111'),
		'website/images/goa.webp', 'Palm-lined Goa beach seen from the water',
		['Airport pickup and drop', 'Daily breakfast', 'North and South Goa tours'],
	),
]

ABROAD_PACKAGES = [
	Package(
		'Bali', 'Bali 4N', 4, 5, Decimal('13500'),
		'website/images/bali.webp', 'Tiered lake temple in Bali with misty hills behind',
		['Private airport transfers', 'Nusa Penida day trip', 'Daily breakfast'],
	),
	Package(
		'Bhutan', 'Thimphu and Paro', 5, 6, Decimal('43500'),
		'website/images/bhutan.webp', 'Tiger\'s Nest monastery on a cliff in Bhutan',
		['Tiger\'s Nest hike', 'Guide and permits', 'Meals and transfers'],
	),
	Package(
		'Dubai', 'Dubai 4N', 4, 5, Decimal('53500'),
		'website/images/dubai.webp', 'Dubai skyline and highways at sunset',
		['Dubai visa', 'Burj Khalifa entry', 'Desert safari and dinner'],
	),
	Package(
		'Italy', 'Rome 2N, Florence 1N, Venice 2N', 5, 6, Decimal('83500'),
		'website/images/italy.webp', 'Colourful houses of Manarola above the sea',
		['Trains between cities', 'Breakfast and entry tickets', 'Travel insurance'],
	),
	Package(
		'England and Scotland', 'London 3N, Glasgow 3N', 6, 7, Decimal('148500'),
		'website/images/london.webp', 'London Eye beside the Thames on a clear day',
		['London Eye entry', 'Edinburgh Castle entry', 'Indian dinners on 5 days'],
	),
	Package(
		'Japan', 'Osaka, Nagoya and Tokyo', 8, 9, Decimal('189000'),
		'website/images/japan.webp', 'Tokyo at dusk with a pagoda and cherry blossom',
		['Bullet train ride', 'English-speaking guide', 'Indian lunches and dinners'],
	),
]

OTHER_DESTINATIONS = ['Kashmir', 'Uttarakhand', 'Nepal', 'Thailand', 'Switzerland', 'Paris']

DEPARTURE_CITIES = [
	'Delhi', 'Chandigarh', 'Mumbai', 'Ahmedabad', 'Bengaluru', 'Hyderabad', 'Kolkata', 'Jaipur', 'Lucknow', 'Pune',
]

REVIEWS = [
	Review(
		'The vehicle was clean and comfortable, the driver was very professional, polite, and always on time.',
		'Prakashreddy Chinta',
	),
	Review(
		'Team was coordinating with us all the time during the trip. We felt homely experience there.',
		'Rajesh Kumar, Delhi', 'Bali',
	),
	Review(
		'Sheetal ji also guide us where we have to go and showed us best places.',
		'Patel Denish, Gujarat', 'Manali, 9 days',
	),
]
