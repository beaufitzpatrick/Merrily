// ---------- Noticeboard jobs with named customers, Arthur's website and the Courier's story (Beau 2026-12-05 asked for it; 2026-12-21 chose it to be developed further) ----------
// All wording here is Claude's, for Beau to review. The faces are Beau's own people pictures (art/notice-faces.webp, cell = picture number minus 1); the customers' names come from the proposed canal cast and can be changed here in one place.
// Canon kept: Figaro does the jobs, he is too small to lift anything, and Arthur keeps him company.
// A scene is a list of [speaker, line] with speakers F Figaro, A Arthur, C the customer, N narration; {q,o} is a choice, v is how well it lands (0 to 2) and rv is the sentence it puts into the customer's review.
const NJOBS=[
{id:'bev',pl:['ski'],pp:15,who:'Bev Aspinall',job:'A morning on the fruit stall',t:'WANTED',note:'Somebody honest for my stall, one morning. Must be able to add up. Must be able to smile. One out of two considered.',h:4,pay:44,e:14,
 s:[['N','Bev\'s stall is six yards of apples, sprouts and opinions, and the queue is already round the corner.'],['C','You\'re the robot, then. Love, you barely come up to my cauliflowers.'],['F','It puts me at eye level with the quality, signora.'],
 {q:'The first customer holds up three bruised pears and asks the price. What does Figaro do?',o:[
  {n:'Tell her they are bruised, and halve the price',v:2,say:[['F','These three have had a difficult journey, signora. Half price, and eat them today.'],['C','You\'ve just cost me money.'],['F','I have just earned you a customer. Look, she is coming back with a basket.']],rv:'He told a customer her pears were bruised before she had noticed, and she came back and bought a basketful.'},
  {n:'Swap them for three good ones and say nothing',v:1,say:[['N','Three good pears go into the bag. Bev watches her profit go in with them.'],['C','Kind. Expensive, but kind.']],rv:'He swapped bruised pears for good ones without a word, which was kind, and came out of my profit.'},
  {n:'Sell her the pears',v:0,say:[['N','She pays, walks ten yards, looks in the bag and walks ten yards back.'],['A','I\'d have told her, lad.'],['F','Yes. I see that now. She is explaining it to me very thoroughly.']],rv:'He sold bruised pears at full price and I had to hear about it till dinnertime.'}]},
 ['N','At eleven the van pulls up with eight sacks of potatoes.'],['C','Get those off for us, would you?'],['N','Figaro looks at the sacks. The sacks are taller than he is.'],['A','He can\'t lift, love. He\'d fold up like a deckchair.'],
 {q:'Eight sacks, and a robot who cannot lift one. What now?',o:[
  {n:'Talk the queue into carrying one each',v:2,say:[['F','Ladies, gentlemen. A cabbage to every person who carries one sack ten paces.'],['N','It takes four minutes. Two of them ask if there are any more.']],rv:'He couldn\'t lift a sack to save his life, so he had eight customers carry one each and thank him for it.'},
  {n:'Carry the potatoes in one at a time',v:1,say:[['F','Four hundred and eleven. Four hundred and twelve.'],['A','I\'ve had shorter holidays.']],rv:'He could not lift a sack, so he carried the potatoes in one at a time. Four hundred and twelve. He counted.'},
  {n:'Leave them to Arthur',v:0,say:[['A','My back will be writing to thee about this.'],['F','I will read it aloud to you, Arthur, while you lie down.']],rv:'The old gentleman ended up shifting my potatoes, which was not what I had in mind.'}]},
 ['C','Go on, take these apples. And tell your friend he can come and be small here any time he likes.']],
 rv0:'I asked for honest or cheerful and got both, in a waistcoat.',rf:'You were right about the cauliflowers, signora. We are still eating the apples.',ra:'My back sends its regards.'},

{id:'harold',pl:['bnl'],pp:19,who:'Harold Midgley',job:'Finding what fell in the cut',t:'LOST IN THE CUT',note:'By the wharf. One pair reading glasses. Also one flask, one tin of papers and my temper. Small hands an advantage. No timewasters.',h:3,pay:36,e:10,
 s:[['N','Harold Midgley sits on a folding stool with a rod, facing the water as if it owes him something.'],['C','You\'re off that teal boat. You came past here like the Flying Scotsman.'],['A','I was doing three mile an hour.'],['C','Aye. Like I said.'],
 {q:'The glasses are somewhere in four feet of brown water. How does Figaro start?',o:[
  {n:'Ask exactly where he sat, then let the water settle',v:2,say:[['F','And you leaned which way, signore? To the left. Then nobody moves for five minutes, please.'],['N','The silt drifts down. Something winks on the bottom, a yard from the edge.'],['C','Well. Somebody taught you to look before you stir.']],rv:'He asked one sensible question, let the water clear and had my glasses out in ten minutes. I have worked with lengthsmen who never learned that.'},
  {n:'Go along the bottom with the magnet',v:1,say:[['N','Up come two windlasses, a kettle, half a bicycle and, hooked on a spoke, the glasses.'],['C','That\'s my windlass. I lost that in 1994.']],rv:'It took him all afternoon and half a bicycle, but he found my glasses, and a windlass I dropped in 1994.'},
  {n:'Wade straight in',v:0,say:[['N','Figaro steps off the edge and vanishes up to the monocle.'],['A','He rusts, you know!'],['F','I do not rust, Arthur. I tarnish. There is a difference, and it is cold.']],rv:'He walked straight in, stirred up every fish between here and Gannow, and had to be fetched out with my landing net.'}]},
 ['N','The tin comes up too. Inside it, dry as a bone, is a fishing licence, three years out of date.'],
 {q:'Harold has not noticed the date. What does Figaro do?',o:[
  {n:'Mention it quietly, once Arthur is out of hearing',v:2,say:[['F','Signore, a small matter, between the two of us.'],['C','Three years. Our Mary used to see to the papers.'],['F','Then we will fill the form in together. I have very neat handwriting.']],rv:'He noticed something I\'d let slide, and had the manners to say so quietly. We put it right between us.'},
  {n:'Hand it back and say nothing',v:1,say:[['C','You went quiet, then.'],['F','I am often quiet, signore.'],['A','He\'s never quiet.']],rv:'He knew more than he said, and I had to work the rest out myself.'},
  {n:'Read the date aloud',v:0,say:[['F','This expired three years ago!'],['N','Two other anglers turn round. Harold studies his float for some time.']],rv:'I\'d have thanked him not to tell the whole bank my business.'}]},
 ['C','Go steady past the moored boats. Not for me. For the ropes.'],['A','I will.'],['C','Aye, well. I\'ll be listening.']],
 rv0:'I do not write reviews.',rf:'For a man who does not write reviews, signore, you have a gift for it.',ra:'Tickover all the way past you next time, Harold. You have my word.'},

{id:'ibb',pl:['bla'],pp:16,who:'Doctor Ibbotson',job:'Counting bats at dusk',t:'ASSISTANT FOR ONE DUSK',note:'Good hearing essential. Must be content to stand quite still and be told about pipistrelles. Biscuits provided. (Dr) M. Ibbotson, retired.',h:3,pay:30,e:8,at:16,
 s:[['N','The light goes. The old mills turn blue, then black, and the doctor holds up a finger for silence and talks all the way through it.'],['C','Now this little box turns their calls into something we can hear, you see, and if I just... oh. Oh dear. It appears to be dead.'],['F','Doctor, I can hear them without the box.'],['C','I beg your pardon?'],
 {q:'Figaro can hear every bat over the wharf. What does he do with that?',o:[
  {n:'Tell the doctor what each one sounds like',v:2,say:[['F','That one is quick, like somebody clicking a pen. That one is lower. She is following the wall. Now she has found something, and it is very exciting.'],['N','The doctor has stopped writing. He is just listening to Figaro listen.'],['C','Thirty years I\'ve wondered what it was like.']],rv:'My detector failed, so he simply told me what he could hear. I have studied bats for thirty years and never been so close to one.'},
  {n:'Just call out the numbers',v:1,say:[['F','Nine. Ten. Eleven, twelve.'],['C','Splendid. Splendid. What was eleven like?'],['F','Like ten, but later.']],rv:'He counted forty-three bats without once looking up. It was accurate. I should have liked a little more conversation.'},
  {n:'Answer them',v:0,say:[['N','Figaro makes a noise nobody else can hear. Every bat over the wharf leaves at once.'],['C','What did you say to them?'],['F','I believed it was good evening.']],rv:'He attempted to greet the bats. The survey will have to be repeated.'}]},
 ['N','Walking back, the doctor falls in beside Arthur.'],['C','And how are you sleeping, Mr Bennett?'],['N','He asks it a little too carefully.'],
 {q:'What does Arthur tell him?',o:[
  {n:'The truth. Badly, since she went',v:2,fx:'doc',say:[['A','I wake at four. I put the kettle on for two and then I put one cup back.'],['C','Yes. I should think you do.'],['N','They walk a good way without saying anything.'],['C','If anybody ever needs a doctor to say he has stood two hours in the cold with you and found you as sound as a bell, you know where I am.']],rv:'His friend and I had a proper talk on the way home. I do not think either of us had planned to.'},
  {n:'Like a log, thank you',v:1,say:[['A','Like a log.'],['C','Good. Good.'],['F','He sleeps like a log that gets up at four.'],['A','Figaro.']],rv:'The robot is a more reliable witness than his friend, medically speaking.'},
  {n:'Who wants to know?',v:0,say:[['A','Did our Margaret put you up to this?'],['C','I don\'t know any Margaret, Mr Bennett. I was only asking.'],['A','No. Well. Sorry.']],rv:'His friend is a guarded man, and I expect he has his reasons.'}]}],
 rv0:'I advertised for good hearing and received rather more than I bargained for.',rf:'The low one by the wall asked after you, doctor.',ra:'I had a full night on Tuesday. Thought you\'d want it for your records.'},

{id:'col',pl:['wig'],pp:21,who:'Big Col',job:'Three years of receipts',t:'HELP',note:'Taxman wants 3 yrs of receipts. They are in the log store. Some of them ARE the log store. Brew always on. Col, Lazy Days.',h:4,pay:48,e:8,
 s:[['N','Col\'s boat sits low with logs. Every gap between them has a bit of paper in it, to stop the rattling.'],['C','I know where everything is. I just don\'t know what it is.'],
 {q:'Eleven hundred scraps of paper. Where does Figaro begin?',o:[
  {n:'Peg them on a line down the boat, by date',v:2,say:[['N','By noon Lazy Days is dressed overall in receipts, January at the bow and December at the tiller.'],['C','It looks like a regatta for accountants.']],rv:'He pegged three years of receipts down the boat in date order. Folk took photographs. I can see where me money went now. Pies.'},
  {n:'Sort them by smell',v:1,say:[['F','Diesel. Bacon. Diesel. Diesel and bacon.'],['C','That\'ll be Fridays.']],rv:'He sorted them by smell. I thought he was having me on, but it added up.'},
  {n:'Start with the tidy ones',v:0,say:[['F','I have finished the tidy ones.'],['C','How many was that?'],['F','Two.']],rv:'He did the easy ones first and then it got dark.'}]},
 ['N','One name turns up every fortnight in winter. Mrs T, half a ton, no charge.'],
 {q:'Two winters of free logs, in the middle of a tax return. What does Figaro say?',o:[
  {n:'Ask who Mrs T is',v:2,say:[['C','Her Frank drove with me. Twenty-two years. She thinks it comes off his pension.'],['F','Then it was never a sale, and there is nothing for the taxman to see.'],['N','Figaro folds those receipts very small and gives them back.']],rv:'He found something in there I don\'t talk about, asked me straight, and then he knew just what to do with it. That\'s all I\'m saying.'},
  {n:'Leave them out and say nothing',v:1,say:[['C','You missed some.'],['F','Did I? How careless.'],['C','Aye. Well. Have another brew.']],rv:'He missed a few out on purpose. We both know which and we both know why.'},
  {n:'Tell him what it has cost him',v:0,say:[['F','You are down six hundred and forty credits on Mrs T alone.'],['C','I\'m not down owt on Mrs T.'],['A','Leave it, lad.']],rv:'Good with numbers. Not everything is numbers.'}]},
 ['C','I\'d pay you in logs, but he\'d never get them home.'],['F','One day, signore.']],
 rv0:'Little fella, big brain, drinks no tea, which I tried not to take personal.',rf:'I would have carried one log. A small one. I want it noted that I offered.',ra:'That was a good brew, Col. We\'ll set a lock for you next time.'},

{id:'lin',pl:['lee'],pp:20,who:'Lin Okafor',job:'Towpath work party',t:'VOLUNTEERS',note:'Saturday. Actually, any day. Bring gloves. It is unpaid, it is usually raining and there is cake. Lin.',h:3,pay:0,e:16,happy:10,
 s:[['N','Fourteen volunteers stand about on Granary Wharf in orange bibs, all talking and none of them picking.'],['C','You\'re Figaro. Brilliant. I\'ve put you down already. I\'ve put him down as well.'],['A','I never said...'],['C','Medium or large?'],
 {q:'Fourteen people, two miles of towpath. How does Figaro get them moving?',o:[
  {n:'Give each of them a stretch, and name it after them',v:2,say:[['F','From the crane to the drain is the Doreen Mile. From the drain to the bridge, the Kevin Reach.'],['N','Nobody has ever picked litter as hard as Doreen picks the Doreen Mile.']],rv:'He gave every volunteer their own stretch of towpath with their name on it. Doreen has been back twice on her own to do hers.'},
  {n:'Get on with it quietly and let them join in',v:1,say:[['N','He starts at the crane with one bag. After ten minutes there are three people behind him. After twenty there are fourteen.']],rv:'He just started, and everyone got embarrassed and followed. I wish I\'d thought of that years ago.'},
  {n:'Make a speech about it',v:0,say:[['F','Friends! In Venice, when I...'],['A','You\'ve never been to Venice.'],['F','When I read about Venice...'],['N','It is a very good speech. It is also forty minutes.']],rv:'Lovely speech. We ran out of daylight.'}]},
 ['N','A lad on the wall watches them. He looks Arthur in the eye and drops his can over the edge.'],
 {q:'What does Arthur do?',o:[
  {n:'Hold out a litter picker and ask his name',v:2,say:[['A','What do they call you?'],['N','A long pause.'],['N','"Jayden."'],['A','I can\'t bend, Jayden, and he can\'t reach. We\'re not much of a team without you.'],['N','He does forty yards. He would like it known that he is not wearing a bib.']],rv:'The old man recruited the lad who\'d been throwing the cans. I have been trying to manage that for two years.'},
  {n:'Pick the can up himself',v:1,say:[['N','It takes Arthur some time to get down there, and longer to get back. The lad looks at his shoes.']],rv:'His friend shamed a teenager without saying a word, and paid for it with his knees.'},
  {n:'Tell him what he thinks of him',v:0,say:[['A','Did nobody ever teach you...'],['N','Whatever they taught him, it was quicker on its feet than Arthur.']],rv:'There was some shouting. I\'ve asked for less shouting.'}]},
 ['C','Same time next week? I\'ve put you down.']],
 rv0:'Thirty-one bags, one bicycle and a parking meter.',rf:'I have asked for a stretch of my own. A short one, for obvious reasons.',ra:'I\'m still wearing the bib. I can\'t find the fastening.'},

{id:'nas',pl:['prj'],pp:7,who:'Nasreen Akhtar',job:'Finding Biscuit',t:'LOST: BISCUIT',note:'Terrier. Answers to his name when it suits him. Last seen Tuesday, travelling east with a sausage. N. Akhtar, Mathematics (retired).',h:3,pay:34,e:14,
 s:[['C','He has been gone for two days. I have worked out the area he could have covered, and it is most of Lancashire.'],['F','And the sausage, signora. Was it large?'],['C','It was a Cumberland.'],['F','Then he did not go far.'],
 {q:'Preston is a big place for a small dog. How does Figaro look?',o:[
  {n:'Think where a dog would take a sausage',v:2,say:[['F','He wants somewhere dry, out of the wind, with his back to a wall, where nobody will ask him to share.'],['N','Behind the boat sheds there is a row of ground floor flats with a low fence. There is also a length of string.'],['C','That is a very respectable piece of reasoning.']],rv:'I had drawn a circle on the map. He asked himself what the dog wanted. I taught reasoning for thirty-four years and I know when I have been beaten.'},
  {n:'Ask every dog on the towpath',v:1,say:[['A','You mean ask the owners.'],['F','I asked the owners as well.'],['N','The ninth dog looks very hard at a row of flats behind the boat sheds.']],rv:'He interviewed nine dogs. I am still not certain he was joking. It worked.'},
  {n:'Walk up and down calling his name',v:0,say:[['F','Biscuit! Biscuit!'],['N','They collect a labrador, two spaniels and a man who sells biscuits.']],rv:'He shouted "Biscuit" along the whole of the docks. We were followed.'}]},
 ['N','Biscuit is on a doorstep, asleep on an old man\'s slippers. There is a bowl with DOG written on it in biro. The biro is fresh.'],['N','"He just turned up," says the old man. "I thought he\'d been left. He\'s been grand company."'],
 {q:'He has gone very quiet. What does Figaro do?',o:[
  {n:'Ask him to come and give Biscuit back himself',v:2,say:[['F','It should be you who tells her how well he has eaten.'],['N','Nasreen looks at the slippers, and at the bowl, and at the old man.'],['C','I walk him at eight and at four, Mr...?'],['N','"Ellison. Ray."'],['C','I am generally in need of somebody to hold the lead while I count things, Mr Ellison.']],rv:'He brought back my dog and, with him, Ray, who now walks with us at four. I did not advertise for that. I had not realised it was missing.'},
  {n:'Tell Nasreen, and let her decide',v:1,say:[['F','There is a man, signora. I believe he has been lonely, and very generous with the ham.'],['C','I see. Then I had better go and thank him properly.']],rv:'He found the dog and told me the whole of it, including the part that was none of his business. I was glad he did.'},
  {n:'Take the dog and go',v:0,say:[['N','The old man undoes the string himself. He says the bowl may as well go with them.'],['A','I didn\'t care for that, lad.'],['F','No, Arthur. Nor did I.']],rv:'Dog returned promptly. The robot seemed troubled by something.'}]}],
 rv0:'Dog lost, dog found.',rf:'Please tell Biscuit that I kept the sausage out of the report.',ra:'Give Ray our best.'},

{id:'kyle',pl:['lan'],pp:2,who:'Kyle Entwistle',job:'Robotics club',t:'ROBOTICS CLUB (me)',note:'Does anyone know about servo motors?? No money but I have got a voucher. Kyle, after 4.',h:2,pay:12,e:6,at:16,
 s:[['N','Kyle has built an arm. It is lying on a bench at the back of the school workshop, shaking like a wet dog.'],['C','You\'re... okay. Hi. You\'re actually him. Okay.'],['F','And this is?'],['C','It\'s meant to pick up an egg.'],['N','There is egg on the ceiling.'],
 {q:'The arm shakes whenever it moves. How does Figaro help?',o:[
  {n:'Take the plate off his own hand and let Kyle look',v:2,say:[['N','Figaro undoes four small brass screws and lays his hand on the bench, open.'],['F','This spring here. It does nothing except say "not so fast".'],['C','You\'ve got a damper. That\'s all it is. I haven\'t got a damper.']],rv:'He took the back off his own hand so I could see how it worked. Nobody has ever let me look inside anything before. The arm works. The egg is fine.'},
  {n:'Ask questions until Kyle works it out',v:2,say:[['F','What does it do just before it shakes?'],['C','It... goes too far. Then it comes back. Then it goes too far again.'],['F','I have known people like that. What do they need?'],['C','Something to slow them down. Oh. OH.']],rv:'He never told me the answer. He just kept asking till I had it. I got it at ten to six.'},
  {n:'Fix it for him',v:0,say:[['N','It takes Figaro ninety seconds. The arm picks up the egg.'],['C','Right. Cool. Thanks.'],['N','He looks at the egg as though it belongs to somebody else.']],rv:'It works now. I don\'t really know why.'}]},
 ['N','Kyle turns a screw over and over in his fingers.'],['C','Can I ask you something? Does it bother you? People saying you\'re just a machine?'],
 {q:'What does Figaro say?',o:[
  {n:'Answer him truthfully',v:2,say:[['F','It did, at first. Then a lady asked me to stay with her husband, and I found I minded about that a great deal more.'],['C','People say stuff to me as well.'],['F','I expect they are often wrong about you too.']],rv:'I asked him something I\'d normally get laughed at for and he gave me a proper answer.'},
  {n:'Make him laugh',v:1,say:[['F','I say: just? I have a monocle.'],['N','It is the first time Kyle has laughed out loud in the building since September.']],rv:'He is really, really funny.'},
  {n:'Change the subject',v:0,say:[['F','This is an excellent egg.'],['C','Yeah. Never mind.']],rv:'He didn\'t want to talk about some stuff, which is fair.'}]},
 ['C','You can have the voucher. It\'s for a sandwich.'],['A','I\'ll see to that.']],
 rv0:'BEST CLUB WE HAVE EVER HAD (it was me and him and the old man).',rf:'Send me word when it can hold a teacup. That is the real examination.',ra:'It was a good sandwich.'},

{id:'edna',pl:['bsj','bur'],pp:4,who:'Edna Clegg',job:'A day in the tea room',t:'TEA ROOM: ONE DAY',note:'The girl has let me down. No dawdling, no telephones, no opinions on my scones. Mrs E. Clegg.',h:5,pay:50,e:18,
 s:[['C','You\'ll need to stand on something.'],['F','I have brought a crate, signora.'],['C','Have you washed your hands?'],['F','I have polished them.'],['N','At half past ten a coach stops outside. It keeps on letting people off.'],
 {q:'Forty for tea, and nine tables. What does Figaro do?',o:[
  {n:'Take every order by heart, table by table',v:2,say:[['F','Table four. One pot, one decaffeinated, one toasted teacake for the gentleman who should not and will.'],['C','You\'ve not written any of it down.'],['F','Signora, it is all I have thought about for three minutes.']],rv:'Forty off a coach and he had every order in his head, right down to who wasn\'t supposed to have butter.'},
  {n:'Bring everybody the same thing, quickly',v:1,say:[['F','Tea. Scone. Tea. Scone. Tea.'],['N','Nobody complains. One man asks if there was ever a menu.']],rv:'He gave the whole coach tea and a scone and they were out by twelve. Not a system I\'d frame, but it worked.'},
  {n:'Ask half of them to come back later',v:0,say:[['N','Half of them do not come back later. They go to the garden centre.']],rv:'He sent twenty of them to the garden centre, which has a cafe. I\'ll say no more.'}]},
 ['N','By four there is one Eccles cake left under the glass, on a plate of its own. A man in good shoes offers double for it.'],['C','I\'m in the back! Whatever it is, you see to it!'],
 {q:'One Eccles cake, and it has been set aside. What does Figaro do?',o:[
  {n:'Tell him it is spoken for',v:2,say:[['F','I regret, signore, that this one has an owner.'],['N','Edna comes out wiping her hands, picks up the plate and puts it down in front of Arthur.'],['C','You\'ve been looking at that since ten o\'clock. Eat.']],rv:'He turned down double for a cake I\'d put by, and I hadn\'t even told him who for. He\'d noticed.'},
  {n:'Cut it in half',v:1,say:[['N','The man has half. Arthur has the other half, and a hard look from Edna, who was not consulted.']],rv:'He cut an Eccles cake in half. I\'ve forgiven him, but it took me till closing.'},
  {n:'Sell it. Double is double',v:0,say:[['C','Where\'s that cake?'],['F','I obtained double, signora.'],['C','That was for your friend, you daft lamp.']],rv:'He sold a cake I\'d kept back for somebody. He was very sorry once I\'d explained who.'}]},
 ['C','Well. You\'ve not let me down.'],['N','From Edna Clegg, that is a brass band.']],
 rv0:'I don\'t hold with robots.',rf:'I still have no opinion on your scones, signora. It is a very high opinion.',ra:'Best Eccles cake on the cut.'},

{id:'niamh',pl:['gar'],pp:1,who:'Niamh Carr',job:'An afternoon at the vet\'s',t:'HANDS NEEDED',note:'Small and steady, one afternoon. You will be scratched. Niamh, at the surgery.',h:3,pay:38,e:10,
 s:[['C','Thank goodness. That\'s Duchess, under the cabinet. She\'s had three of us today.'],['N','Two green eyes look out from under the cabinet. So does a paw.'],
 {q:'Duchess is not coming out. What does Figaro do?',o:[
  {n:'Lie down on the floor and wait',v:2,say:[['N','He lies on the lino and dims his eyes. Nothing happens for eleven minutes. Then there is a cat asleep on his chest.'],['F','I am warm just there. It is the battery.'],['C','I\'m a trained professional and I\'ve never thought of just lying down.']],rv:'He lay on the floor until the angriest cat in Garstang went to sleep on him.'},
  {n:'Reach in. He is made of brass',v:1,say:[['N','There is a sound like cutlery. He comes out holding the cat, with a signature down one arm.'],['F','It will polish out.']],rv:'He reached in where nobody else dared. The scratches are on him and not on me, so thank you.'},
  {n:'Use Arthur\'s sandwich',v:1,say:[['A','That\'s my dinner.'],['F','It was, Arthur.']],rv:'He bribed Duchess with his friend\'s lunch. Not in the textbook. Worked.'}]},
 ['N','The last appointment is a man in his seventies with a very old collie, wrapped in a tartan blanket. Nobody has to say what the appointment is for.'],['N','Niamh puts her pen down. The man sits in the waiting room and strokes the dog\'s ears, over and over.'],
 {q:'There are ten minutes to wait.',o:[
  {n:'Arthur sits down next to him',v:2,say:[['A','What\'s his name?'],['N','"Fly."'],['A','Was he?'],['N','"Like the wind," says the man, and tells him about it. They go in together, all three of them.']],rv:'At the end of the day his friend sat with a client who shouldn\'t have been on his own. He didn\'t ask. He just went and sat down.'},
  {n:'Figaro turns the sign round and gives them the room',v:2,say:[['N','He turns the sign to closed and the radio off. He takes the telephone off its hook and holds it, so that it cannot ring.']],rv:'He knew when to switch the radio off. You can\'t teach that. I\'ve tried.'},
  {n:'Get on with the sweeping',v:0,say:[['N','The broom is very loud in there. After a moment he stops.']],rv:'He\'s a hard worker. There\'s a time for sweeping, and we had a word about it.'}]},
 ['C','Same again tomorrow, if you were stopping. I know. You\'re not stopping.']],
 rv0:'Steady hands, good heart, sheds nothing.',rf:'I have told Arthur I am now a qualified cushion.',ra:'Tell him I was glad to hear about Fly.'},

{id:'gareth',pl:['car'],pp:6,who:'Gareth Pym',job:'The water vole survey',t:'VOLE SURVEY',note:'Quiet people only. Meet at the bridge. I had the map a minute ago. Gareth.',h:3,pay:32,e:12,
 s:[['C','Right. So. There were nine pairs along here the year before last, and I\'ve got the map with all the burrows on it right... it was in this pocket.'],['A','Is that it on your back?'],['C','That\'s last year\'s.'],
 {q:'No map, two miles of bank and an animal the size of a bread roll. How do they look?',o:[
  {n:'Ask what a vole would want, and look there',v:2,say:[['C','Steep bank, soft earth, plenty to eat, no mink.'],['F','Then not here, not here, and not here. There.'],['N','A small brown face looks back at them, chewing.']],rv:'I lost the map, so he asked me what voles like and walked straight to one. I\'m an ecologist. I do know what voles like. I just hadn\'t asked me.'},
  {n:'Walk every yard of it',v:1,say:[['N','Two miles there, two miles back. On the last hundred yards there is a plop.'],['C','That\'s the noise! That\'s the noise they make!']],rv:'Four miles at the speed of a heron. We heard one. I nearly cried.'},
  {n:'Guess',v:0,say:[['F','Here.'],['N','It is a duck.']],rv:'We found a number of ducks.'}]},
 ['N','One vole. One, all afternoon. Gareth turns his pencil over.'],['C','Thing is, if it\'s five or more the bank gets protected. If it\'s one, they\'ll have the diggers in by spring.'],['N','He looks at the form. He looks at Figaro.'],
 {q:'What goes on the form?',o:[
  {n:'One. And then come back at dusk and look again',v:2,say:[['F','We write one, because we have seen one. Then we have a flask and wait.'],['N','They come out with the first star. Two, then a third, then a whole family in a row along the bank like people waiting for a bus.'],['C','Six. That\'s six! That\'s a true six!']],rv:'I was tempted to write down a number I hadn\'t seen. He made me stop and wait for the real one. Six. The bank is safe.'},
  {n:'One. That is what they saw',v:1,say:[['C','One. Yes. No, you\'re right. It has to be right.']],rv:'He wouldn\'t let me fudge it. He was right, and I\'ll be back there every night this week till I find the others.'},
  {n:'Five. Who would ever know?',v:0,say:[['A','You\'d know.'],['N','Gareth writes five, and rubs it out, and writes it again.']],rv:'We put down five. I haven\'t slept very well.'}]}],
 rv0:'An excellent day, and I\'ve only lost one glove.',rf:'Your map is in your hood, signore. I did not like to say.',ra:'Saw a kingfisher the morning after. Thought you\'d want it written down.'},

{id:'dev',pl:['liv'],pp:13,who:'Dev Malik',job:'Dev\'s flat batteries',t:'LIGHTS WENT OFF',note:'I write software. I do not understand why the lights went off. I have tried turning the boat off and on again. Dev, Tumbleweed.',h:2,pay:40,e:6,
 s:[['N','Tumbleweed is dark and smells of toast. Dev is wearing two jumpers and a head torch.'],['C','I\'ve got three screens, a kettle, a toaster and a hair dryer. That\'s normal, right?'],['A','Not on a boat, lad.'],
 {q:'The batteries are as flat as the canal. How does Figaro put it right?',o:[
  {n:'Show him how to read the battery meter himself',v:2,say:[['F','This number is your money. The toaster is a very expensive friend.'],['C','So it\'s a budget. It\'s just a budget! Why does nobody say that?'],['A','We do. You were in the hair dryer.']],rv:'He explained boat batteries as a bank account and it all made sense. I have now said goodbye to the toaster.'},
  {n:'Ask what he switched on last',v:1,say:[['C','Everything. I was cold.'],['N','They find it between them: the kettle and the hair dryer, together, at eleven at night.']],rv:'He did the thing I tell customers to do. What changed? I changed. I plugged in a hair dryer.'},
  {n:'Fix it and leave',v:0,say:[['N','The lights come on. By the time they reach the bridge, the lights have gone off again.']],rv:'It worked for eleven minutes.'}]},
 ['C','Can I ask you something? Professionally? Could I see how you think? Like, the actual logs?'],['N','Figaro adjusts his monocle, which means he is enjoying himself.'],
 {q:'What does Figaro answer?',o:[
  {n:'A question for a question',v:2,say:[['F','You may ask one thing, and then I may ask one thing.'],['C','Okay. What do you think about when nobody\'s talking to you?'],['F','Whether he has eaten. Now. When did you last ring your mother?'],['N','There is a very long silence on Tumbleweed.']],rv:'I asked how he thinks. He asked when I\'d last rung my mum. I rang my mum.'},
  {n:'Certainly not, signore',v:1,say:[['F','A gentleman does not show his logs.'],['C','That\'s fair. That\'s actually really fair.']],rv:'He declined to show me his source code and I have never respected anyone more.'},
  {n:'Tell him everything, from the beginning',v:0,say:[['F','I was made on a Tuesday...'],['N','Arthur goes to look at the ducks. When he comes back they have reached Wednesday.']],rv:'I now know a great deal about Figaro. It is late.'}]}],
 rv0:'Support ticket closed.',rf:'How is your mother?',ra:'Get some coal in, lad. You can\'t heat a boat with a hair dryer.'},

{id:'ffion',pl:['cho'],pp:14,who:'Ffion Hale',job:'Unpacking the kiln',t:'KILN OPENING!',note:'Ninety mugs to come out and not one of them insured. If you have ever dropped anything you loved, please do not apply. Ffion x',h:3,pay:36,e:10,
 s:[['N','The kiln door opens on ninety mugs, still ticking as they cool. Ffion has her hands over her eyes.'],['C','Just tell me. No, don\'t. No, do.'],
 {q:'The very first mug has a hairline crack. Nobody has touched it yet. What does Figaro do?',o:[
  {n:'Tell her straight away',v:2,say:[['F','One is cracked, signorina. It was cracked before I arrived. There are eighty-nine more, and I can hear that they are sound.'],['N','He taps the next one with a fingernail. It rings like a small bell. Ffion starts to laugh.']],rv:'He told me the bad news first and then rang every one of the others like a bell to show me they were all right. I could have kissed him.'},
  {n:'Suggest filling the crack with gold paint',v:1,say:[['F','In Japan they mend them with gold, so that the crack is the best part.'],['C','I\'ve got gold paint. I\'ve got LOADS of gold paint.']],rv:'He turned a cracked mug into the prettiest one on the stall.'},
  {n:'Put it at the back',v:0,say:[['N','She finds it at the back.'],['C','You could\'ve just said.'],['F','Yes. I could.']],rv:'He hid a cracked one at the back so as not to upset me. It upset me.'}]},
 ['N','At the stall a man turns a mug round in his fingers. "They\'re all a bit wonky," he says.'],
 {q:'What does Figaro tell him?',o:[
  {n:'Ask him to hold it properly, in both hands',v:2,say:[['F','Two hands, signore. As if it were cold and somebody had just brought it to you.'],['N','The man holds it. His thumb finds the dent where Ffion\'s thumb was.'],['N','He buys six.']],rv:'Somebody called my mugs wonky, and he had the man hold one until he understood it. He bought six.'},
  {n:'That is the point. No two are alike',v:2,say:[['F','If you want them all the same, there is a shop. It is very bright, and nobody in it will remember you.']],rv:'He told a man that if he wanted them all the same there was a shop for that. I want it on a sign.'},
  {n:'Turn the wonky side to the wall',v:0,say:[['F','I have arranged them so that it does not show.'],['C','Oh.']],rv:'He turned them all round so the wobbles didn\'t show. I like the wobbles.'}]}],
 rv0:'Ninety mugs out, ninety mugs down, no tears. Well, some.',rf:'Every one of them had a slightly different note. I have remembered the tune.',ra:'He\'s been tapping my mugs ever since.'},

{id:'callum',pl:['bwk'],pp:18,who:'Callum Reid',job:'Sitting for a painter',t:'model wanted (sorry)',note:'Boat, man or robot. You would only have to be still. It is fine if not. Callum.',h:3,pay:28,e:4,
 s:[['N','Callum has set his easel up where he can see Merrily, and so that nobody can see the easel.'],['C','Just... as you were. If that\'s all right. Sorry.'],
 {q:'What does Figaro do while he is being painted?',o:[
  {n:'Stand in the good light and stop talking',v:2,say:[['N','It is the longest Figaro has ever been silent in company. Arthur checks him twice.'],['C','That\'s... yes. That\'s it. That\'s lovely.']],rv:'He stood perfectly still for two hours. The old man says it has never happened before.'},
  {n:'Strike a pose',v:1,say:[['N','One foot on the gunwale, one hand on the lapel, chin toward Leeds.'],['C','You look like a statue of somebody who\'s done something.'],['F','Thank you.']],rv:'He posed like an admiral. It wasn\'t what I had in mind, and it is now my favourite sketch.'},
  {n:'Offer some thoughts on the composition',v:0,say:[['F','A little more sky, perhaps. And a little more of me.'],['C','Oh. Right. Sorry.']],rv:'He had a lot of suggestions. They were probably good.'}]},
 ['N','When it is finished Callum turns the board to his chest and goes red to the ears.'],
 {q:'He clearly does not want to show it.',o:[
  {n:'Say you would like to see it, when he is ready',v:2,say:[['N','Nobody says anything. A moorhen crosses the canal and comes back. Callum turns the board round.']],rv:'I don\'t show people. They didn\'t push. So I showed them.'},
  {n:'Let Arthur ask him',v:1,say:[['A','Go on, lad. I\'ve seen worse. I\'ve been worse.'],['N','Callum laughs in spite of himself and turns the board round.']],rv:'The old man talked me into showing it. I\'m glad.'},
  {n:'Look when his back is turned',v:0,say:[['N','Figaro is not built for creeping. Callum hears him and, after a moment, just turns the board round.']],rv:'He had a look before I was ready. I\'d have got there.'}]},
 ['N','It is Merrily, in the last of the light. Figaro is on the roof. Arthur is at the tiller, standing well over to one side.'],['C','I left room there, next to you. I don\'t know why. It just looked as if there was meant to be somebody.'],['N','Arthur looks at the space for a long time.'],['A','Aye, there was. She\'d have stood just there.']],
 rv0:'I didn\'t think anyone would answer the notice.',rf:'You painted my moustache with great respect. I noticed.',ra:'You got the light right, lad. And the other thing.'},

{id:'agnes',pl:['bin'],pp:22,who:'Agnes Fell',job:'Walking Tam',t:'DOG WALKED, PLEASE',note:'While my hip mends. He is old and slow and so am I. A. Fell, Snowdrop.',h:2,pay:22,e:10,
 s:[['N','Agnes Fell opens the hatch a little way and hands out a lead. On the other end is a spaniel, grey to the eyebrows.'],['C','He knows the way.'],['N','He does. He takes them along the towpath at the pace of a church procession, stops at a bench, and sits.'],
 {q:'Tam will not move. What do they do?',o:[
  {n:'Sit down with him',v:2,say:[['N','The three of them sit in a row and watch the water. After a quarter of an hour Tam sighs, gets up and turns for home, as if something has been done properly.']],rv:'He sat with Tam at the bench for as long as Tam wanted.'},
  {n:'Try him with a biscuit',v:1,say:[['N','Tam takes the biscuit. Tam stays where he is. He looks at them kindly.'],['A','He\'s not lost, lad. He\'s visiting.']],rv:'They worked out about the bench in the end. Tam had a biscuit out of it.'},
  {n:'Turn him round and head back',v:0,say:[['N','He comes, because he is a polite dog. He looks back at the bench until the bend.']],rv:'He was brought back early. He stood at the hatch a while, looking up the path.'}]},
 ['N','Agnes is waiting at the hatch.'],['C','Did he stop at the bench?'],
 {q:'What does Arthur say?',o:[
  {n:'He did. We stopped with him',v:2,say:[['A','He did. We stopped with him.'],['C','Forty-one years we sat there.'],['A','It\'s the evenings, isn\'t it.'],['C','It\'s the evenings.'],['N','She does not shut the hatch straight away.']],rv:'The gentleman understood about the bench.'},
  {n:'Ask who the bench was for',v:1,say:[['A','Who sat there with you?'],['C','George did.'],['N','She says it as though she has not said it aloud for some time.']],rv:'The gentleman asked me about George. People don\'t.'},
  {n:'Tell her he was no trouble',v:0,say:[['A','No trouble at all.'],['C','No. He never is.'],['N','The hatch closes. Arthur stands looking at it.'],['A','I should have said something there.']],rv:'They were no trouble.'}]}],
 rv0:'Tam was walked.',rf:'He walks at exactly the right speed, signora. It is everybody else.',ra:'It\'s no bother, Agnes. Any time.'},

{id:'priya',pl:['sal','shi'],pp:17,who:'Priya',job:'A bicycle by seven o\'clock',t:'BIKE GONE WRONG',note:'Night shift starts at seven. Please, anyone. Priya, by the bridge. I am the one who rings the bell. Sorry about the bell.',h:2,pay:26,e:8,
 s:[['N','The bicycle is upside down on the towpath. Priya is in her uniform with oil up to the elbows.'],['C','I\'ve got ninety minutes, a flat tyre and eleven patients. Hi. Sorry. Hi.'],
 {q:'Ninety minutes. What does Figaro do?',o:[
  {n:'Mend the tyre, then check the brakes as well',v:2,say:[['N','The tyre takes ten minutes. Then he spins the back wheel, puts his ear to it and frowns.'],['F','When did it last stop when you asked it to?'],['C','...I sort of plan ahead.'],['F','Not any more, signorina.']],rv:'I asked for a puncture. He found my brakes were hanging on by a thread and did those too. He may have saved me a night in my own hospital.'},
  {n:'Offer her a cup of tea first',v:1,say:[['N','She drinks it standing up, and then sitting down, and then she breathes out for what looks like the first time today.'],['N','The tyre is done with an hour to spare.']],rv:'They made me sit down with a cup of tea before anybody touched the bike. I didn\'t know I needed it.'},
  {n:'Mend the tyre as fast as he can',v:1,say:[['N','Nine minutes and four seconds. He would like it to be timed again.']],rv:'Puncture mended in nine minutes. I was early. I am never early.'}]},
 ['N','She looks at Arthur while she packs her bag, the way nurses do.'],['C','And who looks after you?'],
 {q:'What does Arthur say?',o:[
  {n:'He does',v:2,say:[['A','He does.'],['N','Figaro becomes very interested in the bicycle pump.'],['C','Good. You\'ve got a better colour than half my ward.']],rv:'I asked the old man who looks after him, and he just nodded at the robot. I see a lot of people who haven\'t got anyone to nod at.'},
  {n:'We look after each other',v:2,say:[['A','Turn and turn about. He does the washing up. I do the worrying.'],['F','It is the other way round, signorina.']],rv:'They look after each other. You can tell in about a minute.'},
  {n:'Why, do I look as if I need it?',v:0,say:[['C','No! No. Sorry. It\'s a habit.'],['A','No, I\'m sorry, love. I get asked it by people who\'ve already decided.']],rv:'I put my foot in it with the old man. He was lovely about it.'}]},
 ['N','She goes off down the towpath like a rocket, and rings the bell, and shouts sorry.']],
 rv0:'Made it with an hour to spare.',rf:'We hear the bell and we say: there goes somebody useful.',ra:'Ring it as loud as you like.'}
];
