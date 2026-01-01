def get_animal_info(animal):
    animals = {
        "cat": {
            "scientific_name": "Felis catus",
            "diet": "Carnivore",
            "habitat": "Domestic environments",
            "classification": "Mammal",
            "lifespan": "12–18 years",
            "size": "3–5 kg",
            "fact": "Cats sleep up to 16 hours a day."
        },
        "dog": {
            "scientific_name": "Canis lupus familiaris",
            "diet": "Omnivore",
            "habitat": "Domestic environments",
            "classification": "Mammal",
            "lifespan": "10–15 years",
            "size": "5–40 kg",
            "fact": "Dogs can understand up to 250 words."
        },
        "cow": {
            "scientific_name": "Bos taurus",
            "diet": "Herbivore",
            "habitat": "Farms and grasslands",
            "classification": "Mammal",
            "lifespan": "18–22 years",
            "size": "400–800 kg",
            "fact": "Cows have best friends."
        },
        "horse": {
            "scientific_name": "Equus ferus caballus",
            "diet": "Herbivore",
            "habitat": "Grasslands",
            "classification": "Mammal",
            "lifespan": "25–30 years",
            "size": "380–1000 kg",
            "fact": "Horses can sleep standing up."
        },
        "lion": {
            "scientific_name": "Panthera leo",
            "diet": "Carnivore",
            "habitat": "Savannas",
            "classification": "Mammal",
            "lifespan": "10–14 years",
            "size": "150–250 kg",
            "fact": "Lions live in groups called prides."
        },
        "tiger": {
            "scientific_name": "Panthera tigris",
            "diet": "Carnivore",
            "habitat": "Forests",
            "classification": "Mammal",
            "lifespan": "8–10 years",
            "size": "90–300 kg",
            "fact": "Every tiger has unique stripes."
        },
        "elephant": {
            "scientific_name": "Loxodonta",
            "diet": "Herbivore",
            "habitat": "Forests and grasslands",
            "classification": "Mammal",
            "lifespan": "60–70 years",
            "size": "2700–6000 kg",
            "fact": "Elephants have excellent memory."
        },
        "deer": {
            "scientific_name": "Cervidae",
            "diet": "Herbivore",
            "habitat": "Forests",
            "classification": "Mammal",
            "lifespan": "10–20 years",
            "size": "30–300 kg",
            "fact": "Male deer grow new antlers every year."
        },
        "monkey": {
            "scientific_name": "Cercopithecidae",
            "diet": "Omnivore",
            "habitat": "Forests",
            "classification": "Mammal",
            "lifespan": "15–30 years",
            "size": "3–40 kg",
            "fact": "Monkeys are very social animals."
        },
        "rabbit": {
            "scientific_name": "Oryctolagus cuniculus",
            "diet": "Herbivore",
            "habitat": "Grasslands",
            "classification": "Mammal",
            "lifespan": "8–12 years",
            "size": "1–2.5 kg",
            "fact": "Rabbits have nearly 360° vision."
        },
        "sheep": {
            "scientific_name": "Ovis aries",
            "diet": "Herbivore",
            "habitat": "Grasslands",
            "classification": "Mammal",
            "lifespan": "10–12 years",
            "size": "45–160 kg",
            "fact": "Sheep recognize human faces."
        },
        "goat": {
            "scientific_name": "Capra aegagrus hircus",
            "diet": "Herbivore",
            "habitat": "Mountains and farms",
            "classification": "Mammal",
            "lifespan": "15–18 years",
            "size": "20–140 kg",
            "fact": "Goats have rectangular pupils."
        },
        "bear": {
            "scientific_name": "Ursidae",
            "diet": "Omnivore",
            "habitat": "Forests",
            "classification": "Mammal",
            "lifespan": "20–30 years",
            "size": "80–600 kg",
            "fact": "Bears can run faster than humans."
        },
        "zebra": {
            "scientific_name": "Equus quagga",
            "diet": "Herbivore",
            "habitat": "Savannas",
            "classification": "Mammal",
            "lifespan": "20–30 years",
            "size": "200–450 kg",
            "fact": "No two zebras have the same stripes."
        },
        "giraffe": {
            "scientific_name": "Giraffa camelopardalis",
            "diet": "Herbivore",
            "habitat": "Savannas",
            "classification": "Mammal",
            "lifespan": "25 years",
            "size": "800–1200 kg",
            "fact": "Giraffes have the same number of neck bones as humans."
        },
        "camel": {
            "scientific_name": "Camelus",
            "diet": "Herbivore",
            "habitat": "Deserts",
            "classification": "Mammal",
            "lifespan": "40–50 years",
            "size": "300–1000 kg",
            "fact": "Camels can survive weeks without water."
        },
        "fox": {
            "scientific_name": "Vulpes vulpes",
            "diet": "Omnivore",
            "habitat": "Forests",
            "classification": "Mammal",
            "lifespan": "5–7 years",
            "size": "3–14 kg",
            "fact": "Foxes use Earth's magnetic field to hunt."
        },
        "wolf": {
            "scientific_name": "Canis lupus",
            "diet": "Carnivore",
            "habitat": "Forests",
            "classification": "Mammal",
            "lifespan": "6–8 years",
            "size": "30–80 kg",
            "fact": "Wolves communicate by howling."
        },
        "panda": {
            "scientific_name": "Ailuropoda melanoleuca",
            "diet": "Herbivore",
            "habitat": "Bamboo forests",
            "classification": "Mammal",
            "lifespan": "20 years",
            "size": "70–120 kg",
            "fact": "Pandas eat bamboo for 12 hours a day."
        },
        "kangaroo": {
            "scientific_name": "Macropus",
            "diet": "Herbivore",
            "habitat": "Grasslands",
            "classification": "Mammal",
            "lifespan": "20 years",
            "size": "18–90 kg",
            "fact": "Kangaroos cannot walk backward."
        }
    }

    return animals.get(animal)