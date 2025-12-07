import os


# The directory where files will be saved
output_dir = "Marine_Animals"
os.makedirs(output_dir, exist_ok=True)


# Data: Dictionary containing filenames and the 3-paragraph content
animals = {
    "Blue_Whale": """The Blue Whale is the largest animal known to have ever lived on Earth, far exceeding the size of the largest dinosaurs. These magnificent marine mammals can grow up to 100 feet long and weigh as much as 200 tons. Their tongues alone can weigh as much as an elephant, and their hearts are the size of a generic car. Despite their massive size, they have a slender, streamlined body that appears blue-gray underwater but mottled upon the surface.


In terms of diet, the Blue Whale feeds almost exclusively on tiny crustaceans called krill. During the feeding season, a single adult can consume up to 4 tons of krill a day. They feed by gulping enormous mouthfuls of water and then pushing it out through their baleen plates, which trap the krill inside. They are found in all oceans except the Arctic, often migrating thousands of miles between feeding grounds in polar waters and breeding grounds in warmer tropical waters.


Blue Whales are generally solitary creatures or travel in small pairs. They are known for their incredibly loud vocalizations; their pulses, groans, and moans can be heard by others up to 1,000 miles away. Unfortunately, aggressive hunting in the 20th century drove them to the brink of extinction. While protections have helped their numbers recover slightly, they remain an endangered species, facing threats from ship strikes and climate change affecting krill populations.""",


    "Great_White_Shark": """The Great White Shark is the largest predatory fish on Earth, known for its size, power, and fearsome reputation. They can grow to an average of 15 feet in length, though some individuals exceed 20 feet and weigh up to 5,000 pounds. They possess a torpedo-shaped body that allows for efficient swimming and a mouth lined with up to 300 serrated, triangular teeth arranged in several rows, which are constantly replaced throughout their lives.


These apex predators inhabit cool, coastal waters around the world. They have a highly adapted sense of smell and can detect a drop of blood in 25 gallons of water. Their diet consists mainly of sea lions, seals, small toothed whales, and sea turtles. Great Whites are known for their ability to breach, launching themselves out of the water to catch prey by surprise from below, a behavior particularly common in waters off South Africa.


Despite their portrayal as mindless man-eaters in movies, Great White Sharks are not naturally aggressive toward humans and often bite out of curiosity rather than predatory intent. They are actually intelligent and inquisitive creatures. However, their populations are decreasing due to overfishing and accidental catching in gill nets, leading the International Union for Conservation of Nature (IUCN) to list them as vulnerable.""",


    "Bottlenose_Dolphin": """Bottlenose Dolphins are among the most intelligent and charismatic marine mammals, easily recognized by their curved mouths which give the appearance of a permanent smile. They typically range from 6 to 13 feet in length and have a sleek, grey body with a dorsal fin that curves backward. They are incredibly agile swimmers, capable of reaching speeds of over 18 miles per hour and leaping high out of the water, a behavior known as breaching.


Found in temperate and tropical waters worldwide, these dolphins are highly social animals that live in groups called pods. These pods can consist of just a few individuals or up to over a thousand. They hunt using echolocation, emitting clicks that bounce off objects and prey to determine their location, size, and shape. Their diet is diverse, consisting mainly of fish, squid, and crustaceans, and they often work together as a team to herd fish into tight balls for easier feeding.


Bottlenose Dolphins are known for their high level of cognitive ability and complex social structures. They have been observed using tools, such as covering their snouts with sponges to protect them while foraging on the sea floor. They also have individual "signature whistles" that function like names, allowing them to identify and call out to specific individuals. While they are not currently endangered, they face threats from habitat degradation and pollution.""",


    "Giant_Pacific_Octopus": """The Giant Pacific Octopus is the largest and longest-lived of all octopus species. Adults weigh an average of 33 pounds and have an arm span of roughly 14 feet, though the largest recorded specimen was much massive. They are easily identifiable by their bulbous head, called a mantle, and their eight arms covered in suckers. They possess the ability to change the color and texture of their skin instantly to blend in with their surroundings, making them masters of camouflage.


Inhabiting the northern Pacific Ocean, these cephalopods prefer the cooler waters found from California to Japan. They live in dens such as small caves or cracks in rocks. They are nocturnal hunters, feeding on shrimp, clams, lobsters, and fish, and have even been known to attack and eat sharks. They use their beak—the only hard part of their body—to crack open the shells of their prey after catching them with their powerful arms.


These animals are incredibly intelligent, capable of solving puzzles, opening jars, and navigating mazes in laboratory settings. However, their life cycle is brief and tragic; they live only 3 to 5 years. Both males and females die shortly after breeding; the female devotes her final months exclusively to guarding her eggs, not eating during this entire period, and passes away soon after they hatch.""",


    "Green_Sea_Turtle": """The Green Sea Turtle is one of the largest sea turtles and the only herbivore among the different species. They are named not for the color of their shells, which are typically brown or olive, but for the greenish color of their cartilage and fat. They can weigh up to 400 pounds and grow to 5 feet in length. Unlike land turtles, they cannot retract their heads into their shells, which makes them more vulnerable to predators on land.


These turtles are found in tropical and subtropical waters around the globe. Adult Green Sea Turtles inhabit shallow lagoons and feed mostly on various species of seagrasses and algae. This specific diet is what gives their fat its distinctive green color. They migrate long distances between their feeding grounds and the specific beaches where they hatched. Remarkably, females will return to the exact same beach where they were born to lay their own eggs.


Green Sea Turtles are currently listed as endangered. They face numerous threats, including the harvesting of their eggs, hunting of adults for meat, and getting caught in fishing gear. Additionally, the loss of nesting beach sites due to coastal development and rising sea levels poses a significant risk to their survival. Conservation efforts, such as protected nesting sites and turtle excluder devices in fishing nets, are helping to stabilize some populations.""",


    "Clownfish": """Clownfish, also known as Anemonefish, are small, brightly colored fish famous for their symbiotic relationship with sea anemones. They are typically orange with three distinct white bands outlined in black, although coloration can vary by species. They grow to be about 4 inches long. Their skin produces a thick layer of mucus that protects them from the stinging tentacles of the anemone, allowing them to live safely among them.


Found in the warm waters of the Pacific and Indian Oceans, particularly around coral reefs, Clownfish rarely stray far from their host anemone. The anemone provides protection from predators, while the Clownfish defends the anemone from parasites and provides nutrients through its waste. They are omnivores, feeding on algae, plankton, and small crustaceans that drift past their home.


An interesting biological trait of the Clownfish is that they are all born male. They live in a strict hierarchy based on size, with the largest and most aggressive individual being the female. If the female dies, the dominant breeding male will change its sex to female, and the next largest male will step up to become the breeding male. This unique adaptation ensures the continuation of the school without the need to find new mates outside their host anemone.""",


    "Orca": """The Orca, or Killer Whale, is the largest member of the oceanic dolphin family. Distinctive for their striking black-and-white coloration, they have a heavy, robust body and a large dorsal fin that can stand up to 6 feet tall in males. They are found in all the world's oceans, from the freezing waters of the Arctic and Antarctic to tropical seas. They are highly agile and fast, reaching speeds of up to 34 miles per hour.


Orcas are apex predators with a diverse diet that depends on their specific population or "ecotype." Some populations feed exclusively on fish like salmon, while others hunt marine mammals such as seals, sea lions, and even large whales. They hunt in coordinated packs, utilizing complex strategies that are passed down through generations. This cooperative hunting style has earned them the nickname "wolves of the sea."


Socially, Orcas have one of the most complex structures in the animal kingdom. They live in matriarchal pods led by older females. Offspring often stay with their mothers for their entire lives. They communicate using distinct dialects of clicks and whistles unique to their pod. Orcas are highly intelligent and emotional animals, but they face threats from pollution, noise disturbance from ships, and the depletion of prey stocks due to overfishing.""",


    "Manta_Ray": """Manta Rays are the largest rays in the world, with wingspans that can reach up to 29 feet. Despite their massive size, they are gentle giants. Unlike stingrays, Manta Rays do not have a stinging barb on their tail, making them harmless to humans. They have a distinctive diamond shape and two cephalic lobes extending from their heads, which they use to funnel water and food into their mouths.


These creatures are pelagic, meaning they live in the open ocean rather than on the bottom, inhabiting tropical and subtropical waters worldwide. They are filter feeders, consuming vast amounts of zooplankton, shrimp, and krill. They are often seen performing underwater somersaults while feeding to maximize their intake of plankton-rich water. Manta Rays must keep swimming constantly to keep oxygenated water flowing over their gills.


Manta Rays have the largest brain-to-body ratio of any fish, suggesting high intelligence. They are known to be curious and will often approach divers. However, they are listed as vulnerable due to overfishing; their gill plates are highly valued in some traditional medicines. Additionally, because they have a very low reproductive rate—giving birth to only one pup every few years—their populations are slow to recover from depletion.""",


    "Seahorse": """Seahorses are truly unique fish, easily recognized by their horse-like head, upright posture, and curled prehensile tail. They range in size from under an inch to over a foot long. Unlike most fish, they do not have scales but rather thin skin stretched over a series of bony plates arranged in rings throughout their body. They are poor swimmers, relying on a small dorsal fin that flutters rapidly to propel them, and they use their tails to anchor themselves to seagrass or coral.


Found in shallow tropical and temperate waters, seahorses are masters of camouflage. They can change color and grow skin filaments to blend in perfectly with their surroundings, which helps them ambush prey and hide from predators. They are carnivorous, sucking up small crustaceans and plankton through their long, straw-like snouts. Because they lack a stomach, food passes through their digestive system quickly, requiring them to eat almost constantly.


Perhaps the most famous trait of the seahorse is its reproduction: the male carries the unborn young. The female deposits her eggs into a brood pouch on the male's abdomen, where he fertilizes them and carries them until they hatch. After a gestation period of a few weeks, the male undergoes muscular contractions to expel the tiny, fully formed young into the water. Sadly, seahorses are threatened by habitat destruction and overfishing for the aquarium trade and traditional medicine.""",


    "Jellyfish": """Jellyfish are free-swimming marine animals with umbrella-shaped bells and trailing tentacles. They are invertebrates, meaning they lack a backbone, and they are composed of about 95% water. They have no brain, heart, or blood, yet they have survived in the oceans for over 500 million years, making them older than dinosaurs. Their tentacles are armed with microscopic stinging cells called nematocysts, which explode on contact to stun prey or defend against threats.


These creatures are found in every ocean, from the surface to the deep sea. Some species are tiny and transparent, while others, like the Lion’s Mane Jellyfish, can have tentacles over 100 feet long. They drift with the ocean currents, though they can pulse their bell to move vertically. Their diet consists of plankton, fish eggs, small fish, and other jellyfish. They digest their food in a simple cavity that serves as both a stomach and an intestine.


Jellyfish populations can fluctuate wildly, sometimes forming massive swarms known as "blooms." While these blooms are natural, they are becoming more frequent due to overfishing of jellyfish competitors and rising ocean temperatures. While some jellyfish stings are merely irritating to humans, others, like that of the Box Jellyfish, contain some of the most potent toxins in the animal kingdom and can be fatal.""",


    "Narwhal": """The Narwhal is a medium-sized toothed whale that lives year-round in the Arctic waters around Greenland, Canada, and Russia. They are often called the "unicorns of the sea" due to the long, spiral tusk protruding from their heads. This tusk is actually an enlarged tooth that can grow up to 10 feet long. While mostly found on males, a small percentage of females also grow a small tusk.


Narwhals are deep divers, often descending to depths of 1,500 meters to feed on Greenland halibut, polar cod, squid, and shrimp. They prefer waters with dense pack ice and migrate with the movement of the ice, moving closer to shore in summer and out to deeper waters in winter. They travel in pods that range from 15 to 20 individuals, though during migration, hundreds or even thousands may gather together.


The exact purpose of the narwhal's tusk has been debated for centuries, but recent research suggests it is a sensory organ with millions of nerve endings, allowing the whale to detect changes in water salinity and temperature. It is also used for visual display and dominance rivalry among males. Narwhals are particularly sensitive to climate change, as they rely on sea ice for protection and feeding patterns.""",


    "Walrus": """The Walrus is a large, flippered marine mammal with a discontinuous distribution about the North Pole in the Arctic Ocean and subarctic seas of the Northern Hemisphere. They are easily recognized by their prominent tusks, whiskers, and bulk. Adult males can weigh more than 4,000 pounds. Their thick skin and layer of blubber keep them warm in the freezing water, and their skin often appears pink in warm weather as blood vessels dilate to release heat.


Walruses are incredibly social animals, often seen hauling out on sea ice or rocky beaches in groups numbering in the thousands. They are bottom feeders, using their sensitive whiskers (vibrissae) to detect shellfish on the dark ocean floor. They favor clams, sucking the meat out of the shell with powerful suction. Their tusks are used for hauling their massive bodies out of the water onto ice, as well as for fighting and maintaining social hierarchy.


Climate change poses a severe threat to walruses. As sea ice melts and recedes, they are forced to rest on land, often far from their feeding grounds. This leads to deadly stampedes when the animals are startled, as well as exhaustion from swimming longer distances to find food. They are also sensitive to noise and disturbance from industrial activities in the Arctic.""",


    "Sea_Otter": """The Sea Otter is the smallest marine mammal in North America, found along the coasts of the Pacific Ocean. Unlike other marine mammals, they do not have blubber to keep them warm. Instead, they rely on their incredibly dense fur—the densest of any animal on Earth—which traps a layer of air against their skin for insulation. They spend the majority of their lives in the water, where they eat, sleep, and even give birth.


Sea Otters are a keystone species, meaning they play a critical role in maintaining the health of their ecosystem, particularly kelp forests. They feed on sea urchins, which graze on kelp. Without otters to keep the urchin population in check, kelp forests can be completely destroyed, creating "urchin barrens." They are also one of the few animals that use tools; they use rocks to crack open the hard shells of clams and abalone while floating on their backs.


Behaviors of the sea otter are often seen as adorable, such as holding hands while sleeping to prevent drifting apart. However, they have a dark history of being hunted to near extinction for their fur in the 18th and 19th centuries. Thanks to international legal protection, their numbers have rebounded, though they are still classified as endangered and remain vulnerable to oil spills, which can ruin their fur's insulating properties.""",


    "West_Indian_Manatee": """The West Indian Manatee, often called the "sea cow," is a large, slow-moving aquatic mammal found in shallow coastal waters and rivers of the southeastern United States and the Caribbean. They have a grey, tapering body that ends in a flat, paddle-shaped tail. Despite their bulk—weighing up to 1,200 pounds—they are graceful swimmers. They are gentle herbivores, spending up to seven hours a day grazing on seagrasses and other aquatic plants.


Manatees are semi-social animals and are distinct for being non-territorial and lacking natural predators. They must surface to breathe air every few minutes, though they can hold their breath for longer when resting. They are migratory animals, moving into warmer natural springs or near power plant discharge canals during the winter because they cannot survive in water temperatures below 68 degrees Fahrenheit.


Conservation of the manatee is a major concern. Because they are slow-moving and frequent shallow waters, they are often struck by boat propellers, leading to injury or death. Many manatees bear scars on their backs from these collisions. Habitat loss and red tide algae blooms also contribute to their mortality. Conservation efforts and speed zones for boats have helped, but they remain a threatened species.""",


    "Lionfish": """The Lionfish is a striking fish known for its red, white, and brown zebra-like stripes and long, flowing pectoral fins. They are native to the Indo-Pacific region but have become famous as an invasive species in the Atlantic Ocean and the Caribbean. They possess venomous spines along their back and underside, which they use for defense. A sting from a lionfish is extremely painful to humans, causing nausea and breathing difficulties, though it is rarely fatal.


In their natural habitat, Lionfish are kept in check by predators and parasites, but in the Atlantic, they have no natural enemies. This allows them to reproduce rapidly; a single female can release two million eggs a year. They are voracious predators with a stomach capable of expanding up to 30 times its normal volume, allowing them to consume massive amounts of small fish and crustaceans, devastating local reef ecosystems.


Because of the threat they pose to coral reefs and native fish populations, many areas encourage the hunting of Lionfish. Divers are often asked to spear them to help control the population. Interestingly, once the venomous spines are removed, Lionfish are edible and are considered a delicacy in some regions, promoting a "eat them to beat them" conservation strategy.""",


    "Hammerhead_Shark": """The Hammerhead Shark is unmistakable due to the unique structure of its head, which is flattened and extended outwards into a "hammer" shape called a cephalofoil. This wide head improves their maneuverability and allows their eyes to be placed on the far ends, giving them a superior visual range and depth perception. There are several species of hammerheads, ranging from the small Bonnethead to the massive Great Hammerhead, which can reach 20 feet in length.


These sharks are found in warm waters along coastlines and continental shelves worldwide. The unique shape of their head is also lined with specialized sensory organs called ampullae of Lorenzini, which allow them to detect the electrical fields created by prey buried in the sand, such as stingrays—their favorite food. They are often seen swimming in large schools during the day, a behavior that is relatively rare among shark species, before separating to hunt alone at night.


Despite their intimidating appearance, most hammerhead species are not considered highly dangerous to humans, though they will defend themselves if provoked. The Great Hammerhead and the Scalloped Hammerhead are currently endangered. They are heavily targeted for their fins, which are used in shark fin soup, and they often suffer high mortality rates when caught accidentally as bycatch in commercial fishing nets.""",


    "Beluga_Whale": """The Beluga Whale is easily recognizable by its stark white color and prominent, bulbous forehead called a "melon." Unlike most other whales, the Beluga has a flexible neck that allows it to turn its head in all directions. They are relatively small whales, reaching lengths of about 13 to 20 feet. They lack a dorsal fin, an adaptation that allows them to swim easily just beneath the sea ice in their Arctic and sub-Arctic habitats.


Belugas are extremely vocal animals, earning them the nickname "canaries of the sea." They communicate using a vast repertoire of clicks, whistles, and chirps. They are highly social and live in groups called pods, which can number from a few individuals to hundreds. They are opportunistic feeders, eating a variety of fish, crustaceans, and worms found in both the water column and on the ocean floor.


These whales are unique in that they molt their skin seasonally. During the summer, they congregate in shallow estuaries and rub themselves against coarse gravel on the riverbeds to remove old, yellowed skin, revealing the fresh white layer underneath. They face threats from climate change as sea ice diminishes, as well as from pollution and industrial noise that interferes with their communication and hunting.""",


    "Sea_Urchin": """Sea Urchins are small, spiny, globular animals belonging to the class Echinoidea. There are about 950 species of sea urchins, inhabiting all oceans and depth zones from the intertidal to 5,000 meters deep. Their hard shells, called tests, are round and spiny, typically ranging from 1 to 4 inches in diameter. They move slowly over the seabed using hundreds of tiny, adhesive tube feet and by pushing with their spines.


These animals are primarily herbivores, feeding on algae and kelp. Their mouth, located on the underside of their body, is equipped with a complex jaw structure known as "Aristotle's lantern," which consists of five calcium carbonate teeth that can scrape algae off rocks. In some ecosystems, if their population is not controlled by predators like sea otters, they can overgraze and destroy kelp forests.


Sea Urchins are an important part of the marine food web, serving as prey for crabs, large fish, sea otters, and birds. They are also a culinary delicacy in many parts of the world; the reproductive organs, or "roe" (uni), are harvested for sushi. While some species have venomous spines that can be painful to humans, most are harmless if not stepped on.""",


    "Starfish": """Starfish, or Sea Stars, are star-shaped echinoderms belonging to the class Asteroidea. Despite their name, they are not fish. They typically have a central disc and five arms, though some species can have up to 40 arms. They have a calcified skin which protects them from predators, and many wear striking colors that camouflage them or scare off attackers. They have no brain and no blood; instead, they use filtered sea water to pump nutrients through their nervous system.


Found in all the world's oceans, from the tropics to frigid polar waters, Starfish are famous for their ability to regenerate lost limbs. In some cases, if a piece of the central disc is attached to a severed arm, an entirely new starfish can grow from it. They move using thousands of tiny tube feet located on the underside of their arms, allowing them to grip rocks and prey with surprising strength.


Most starfish are carnivores that prey on mollusks like clams, oysters, and snails. Their feeding method is unique and somewhat gruesome: they use their tube feet to pry open the shell of their prey, then push their stomach out through their mouth and into the shell to digest the prey alive. Once digestion is complete, the stomach retracts back into the body. This allows them to eat prey much larger than their tiny mouths would otherwise allow.""",


    "Moray_Eel": """The Moray Eel is a family of cosmopolitan eels with approximately 200 species. They have a snake-like body, lack pelvic and pectoral fins, and have a dorsal fin that runs the length of their body. They vary greatly in size; the Snyder's moray is only 4.5 inches long, while the slender giant moray can reach 13 feet. They are often patterned with spots or stripes, which help them blend into the coral reefs and rocky crevices where they live.


Moray Eels are ambush predators. They spend most of their time hidden in holes and crevices with just their heads visible, waiting for unsuspecting fish or crustaceans to swim by. They have a second set of jaws in their throat called pharyngeal jaws. After capturing prey with their main jaws, the pharyngeal jaws shoot forward to grab the food and pull it down the eel's throat.


These eels are generally solitary and are known to be territorial. While they have a reputation for being vicious, they usually only bite humans in self-defense or mistaken identity (such as mistaking a finger for a sausage). They often keep their mouths open to breathe, which displays their sharp teeth and makes them look more aggressive than they actually are. They are often accompanied by cleaner shrimp, which eat parasites off the eel's skin and even from inside its mouth.""",


    "Humpback_Whale": """The Humpback Whale is a species of baleen whale capable of growing to 50 feet long and weighing 40 tons. They are easily identified by their long pectoral fins, which can be up to 15 feet in length, and their knobby heads. They are famous for their acrobatic surface behaviors, including breaching (jumping out of the water) and slapping the water with their tails and fins, which scientists believe may be forms of communication or play.


These whales are found in oceans and seas around the world and typically migrate up to 16,000 miles each year. They feed in polar waters during the summer and migrate to tropical or subtropical waters to breed and give birth in the winter. During the winter breeding season, they do not eat and live off their fat reserves. They are filter feeders, consuming krill and small fish using a technique called "bubble net feeding," where a group of whales blows bubbles in a circle to trap fish before swimming upward with mouths open to catch them.


Male Humpback Whales are famous for their complex songs, which can last up to 20 minutes and be repeated for hours. All males in a population sing the same song, which evolves gradually over time. Once hunted to the brink of extinction, populations have rebounded significantly due to conservation efforts, making them a favorite subject for whale watchers globally.""",


    "Stingray": """Stingrays are a group of sea rays, which are cartilaginous fish related to sharks. They are flattened bodies with eyes on top and mouths on the bottom, perfectly adapted for life on the sea floor. They propel themselves by undulating their large pectoral fins like wings. Their most defining feature is the barbed stinger on their tail, which can inject venom. This is used exclusively for self-defense, not for hunting.


Stingrays are found in shallow coastal waters in temperate and tropical seas. They spend the majority of their time inactive, partially buried in sand, moving only with the sway of the tide. This camouflage hides them from predators like sharks and allows them to ambush prey. They feed on mollusks, crabs, and small fish, which they crush with their powerful, plate-like teeth.


Despite their infamous stinger, Stingrays are generally docile and curious creatures. Divers can often swim safely alongside them. Accidents usually happen when a person steps on a ray buried in the sand, causing the tail to whip up defensively. To avoid this, beachgoers are often advised to do the "stingray shuffle," sliding their feet through the sand to warn the rays of their approach.""",


    "Pufferfish": """Pufferfish, also known as blowfish, are clumsy swimmers that can inflate their bodies into a ball shape to evade predators. They achieve this by ingesting huge amounts of water (or air if outside the water) into their highly elastic stomachs. This rapid transformation makes them difficult to bite and swallow. Many species also have spines on their skin that stick out when the fish is inflated.


Most Pufferfish contain a potent toxin called tetrodotoxin, which makes them foul-tasting and often lethal to fish. To humans, this toxin is up to 1,200 times more poisonous than cyanide. There is enough toxin in one pufferfish to kill 30 adult humans, and there is no known antidote. Despite this, the meat of some species is considered a delicacy in Japan (called Fugu), prepared only by highly trained and licensed chefs who know how to cut the meat without contaminating it.


They are found in tropical and subtropical ocean waters, with some species living in brackish or fresh water. They have four large teeth fused into an upper and lower plate, giving them a beak-like appearance. They use this beak to crush the shells of snails, crabs, and urchins. If their teeth are not worn down by eating hard foods, they can grow too long and prevent the fish from eating.""",


    "Swordfish": """The Swordfish is a large, highly migratory, predatory fish characterized by a long, flat, pointed bill. They are popularly known as broadbills. They can grow over 14 feet in length and weigh more than 1,000 pounds. Their streamlined bodies allow them to be incredibly fast swimmers, capable of reaching speeds of 60 miles per hour. They lose all their teeth and scales by adulthood.


Swordfish are found in temperate and tropical parts of the Atlantic, Pacific, and Indian Oceans. They are unique in that they have special organs next to their eyes that heat their eyes and brain. This improves their vision and allows them to hunt effectively in the cold, deep waters where they dive to catch squid and fish. They use their sword not to spear prey, but to slash at schools of fish, stunning or injuring them to make them easier to catch.


Because of their size and strength, Swordfish are a prized sport fish and a valuable commercial catch. However, overfishing has been a major concern. Regulations in various countries have been implemented to help stocks recover. They are generally solitary animals, rarely seen swimming in schools, and are known to be aggressive if harpooned.""",


    "Bluefin_Tuna": """The Atlantic Bluefin Tuna is one of the largest, fastest, and most gorgeously colored of all the world’s fishes. They are torpedo-shaped with metallic blue on top and shimmering silver-white on the bottom, helping them camouflage from above and below. They can reach lengths of 10 feet and weigh up to 1,500 pounds. Built for speed and endurance, they have retractable fins to reduce drag.


These tuna are warm-blooded, a rare trait among fish, which allows them to seek food in the frigid waters of the North Atlantic and dive to great depths. They are tremendous predators from the moment they hatch, seeking out schools of herring, mackerel, and eels. They are highly migratory, crossing the Atlantic Ocean in a matter of months, often returning to the same spawning grounds in the Mediterranean or Gulf of Mexico.


Bluefin Tuna are highly prized for sushi and sashimi, particularly in Japan. This high demand has led to severe overfishing, pushing the species towards extinction in recent decades. A single large fish can sell for hundreds of thousands, or even millions, of dollars. International quotas and strict fishing regulations are now in place to try and save the population, but illegal fishing remains a problem.""",


    "Lobster": """Lobsters are a family of large marine crustaceans. They have long bodies with muscular tails and live in crevices or burrows on the sea floor. Three of their five pairs of legs have claws, including the first pair, which are usually much larger than the others. In many species, like the Maine Lobster, one claw is a "crusher" used for breaking shells, and the other is a "cutter" used for tearing soft flesh.


Lobsters are found in all oceans, dwelling on rocky, sandy, or muddy bottoms. They are generally nocturnal, coming out at night to scavenge for food. Their diet includes fish, mollusks, other crustaceans, worms, and some plant life. They grow by molting, a process where they struggle out of their old hard shell and absorb water to expand their size before the new shell hardens. During this time, they are very vulnerable to predators.


Lobsters are biologically fascinating because they show negligible senescence, meaning they do not slow down, weaken, or lose fertility as they age. Some larger lobsters are estimated to be 50 to 100 years old. They are a major commercial seafood product, though historically they were once considered "poor man's food" and served to prisoners because they were so abundant and considered bottom-feeders.""",


    "Blue_Crab": """The Blue Crab is a swimming crab found in the waters of the western Atlantic Ocean and the Gulf of Mexico. It is easily identified by its bright blue claws and olive-green shell. Its scientific name, Callinectes sapidus, translates to "beautiful savory swimmer." The rear legs of the Blue Crab are modified into paddles, allowing them to swim effectively, unlike many other crab species that only crawl.


These crabs inhabit estuaries and brackish coastal lagoons. They are opportunistic omnivores, eating almost anything they can catch, including clams, oysters, fish, plants, and even other crabs. They are noted for their aggressive nature and sharp claws. Like lobsters, they must molt to grow. "Soft-shell crabs" are simply Blue Crabs that have just molted and are harvested before their new shell hardens.


The Blue Crab is a vital part of the economy and ecosystem, particularly in the Chesapeake Bay area. However, populations fluctuate based on water quality, habitat loss, and fishing pressure. They have a short lifespan of about 3 to 4 years. Females mate only once in their lives, just after their final molt, but can store the sperm to produce multiple broods of eggs over their remaining life.""",


    "Squid": """Squid are cephalopods with elongated bodies, large eyes, eight arms, and two tentacles. They are soft-bodied mollusks related to octopuses and cuttlefish. There are over 300 distinct species, ranging from the tiny sepiolid squid, which is less than an inch long, to the elusive Colossal Squid, which can weigh over 1,000 pounds. They move by jet propulsion, sucking water into their mantle cavity and expelling it through a siphon.


Squid are voracious predators found in both coastal and deep-ocean waters. They use their two long tentacles to snatch prey and bring it toward their beak-like mouth. Many species are capable of releasing a cloud of dark ink to confuse predators, giving them time to escape. Some deep-sea squid are bioluminescent, meaning they can produce their own light to attract prey or communicate in the darkness.


Squid have complex nervous systems and are considered highly intelligent for invertebrates. They grow very rapidly and have short lifespans, usually only living for one or two years. They are a crucial food source for many marine animals, including sperm whales, sharks, and seals, as well as a popular food source for humans (calamari) worldwide.""",


    "Anglerfish": """The Anglerfish is famous for its bizarre and somewhat frightening appearance, specifically the deep-sea varieties. They have large heads and enormous crescent-shaped mouths filled with long, translucent teeth. Their most distinct feature is a piece of dorsal spine that protrudes above their mouths like a fishing pole. At the tip of this spine is a fleshy lure that lights up (bioluminescence) to attract prey in the pitch-black depths.


These fish live in the deep Atlantic and Antarctic oceans, often a mile below the surface. Because food is scarce in the deep sea, the Anglerfish is not a picky eater. Its jaw is distensible, and its stomach can expand to swallow prey up to twice its own size. They are patient hunters, sitting motionless and waiting for a fish or crustacean to get close to their glowing lure before snapping their jaws shut.


The reproductive strategy of the deep-sea anglerfish is one of the strangest in nature. The males are tiny compared to the females and lack the digestive system to survive long on their own. When a male finds a female, he bites into her skin and releases an enzyme that fuses their bodies together. He eventually atrophies until he is nothing more than a pair of gonads attached to the female, providing sperm whenever she is ready to spawn.""",


    "Barracuda": """The Barracuda is a large, snake-like fish known for its fearsome appearance and ferocious behavior. They have prominent, sharp-edged, fang-like teeth that are set in sockets of their large jaws. They can grow up to 6 feet in length. They are silvery in color with dark spots or stripes, making them difficult for prey to see against the shimmering surface of the water or the sandy bottom.


Barracudas are found in tropical and subtropical oceans worldwide, often near the surface or around coral reefs and sea grasses. They are opportunistic predators that rely on surprise and short bursts of speed—up to 27 mph—to overtake their prey. They eat fish, including jacks, grunts, groupers, and snappers. Young barracudas often swim in schools for protection, while adults are typically solitary.


While they have a reputation for attacking humans, this is relatively rare. Attacks usually occur because the barracuda mistakes a shiny object, such as jewelry or a dive watch, for the glint of a fish scale. They are popular game fish due to the strong fight they put up when hooked. However, large barracudas are often avoided as food because their flesh can contain ciguatera toxin, which causes severe illness in humans."""
}


# Loop through the data and create the files
for name, content in animals.items():
    # Create the file name (e.g., "Blue_Whale.txt")
    filename = f"{name}.txt"
    filepath = os.path.join(output_dir, filename)
    
    # Write the content to the file
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)


print(f"Success! 30 text files have been created in the '{output_dir}' folder.")