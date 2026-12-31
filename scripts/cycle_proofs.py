"""Finite checks for the incremental releases after 5.1. No predictions or stored keys."""


REGISTERED = {'5.2': {'s52a': 'f98e482c4d06f1308d2c665712d0992864ac96dbd1eb5d36c6300660e93ff27d', 's52b': 'd1e5f80c2c7c1c5cbd02fc7a5edb662296ade7d7eb01a9a5ed366bd4eeec48e7', 's52c': '1b81e797d70bb49c324e0c54f923e1f7c7d8bef3435b2e9ae627e0ade02e0eae', 's52d': '566c257344adb9af486821a15b34401f9d891ec05f4962df3f9397b6f3fe299d', 's52e': '45d8e95b67f3aecf75a655ac0e327c0445f6029aaf4044776237ac32100edc7f', 's52f': 'f38ec0d36106c0aa389f2211c7139a71f21915c8ed612e924f4548b4f7079f62', 's52g': 'fc3e1b52c7b2e61b935b5440b0c87c2971cfde7d3a99d36cf37e2ec662186e30', 's52h': '23343d3221f43923bd16c71e27df57e76e053056a122d16790407e5717ce00bb', 's52i': 'c8a4f761bdd05fe76e320f80da6f345c30acc32ad07ada8a48eac283af8677f5', 's52j': 'bd555bebb9bb8f0c907699b59b41508483505d7b81729de756d63935edebfedd', 's52k': '5b5c069be6d5091d88f29ac95afbfcc66ad0e527ff418709d4d88083d082b782', 's52l': 'd0b672449502b8bf98a0e00699f50c00664203380af76c740fb3af48dab16c67', 's52m': '07fc76991ddbcaccd5c50703c464a9b80927a5ec7b25efefe03661a005580d3f', 's52n': 'a8ab413b32d2a3da06cae03a3b6328ab17a9dcaaf28031eb03ef2494978e1cf7', 's52o': '6372a2bdd0ab5f913536a65af95076d940235b78597e244fb2f422d829020f43', 's52p': 'b83296c4615da510220aa2b1924ac8f0bf8d523b860a9dd2f271f5350812e9ef', 's52q': 'd09ef32211f08f5976d6861acb3d263e2261cf1a065f59ac693f3da17babce41', 's52r': '24bad300a413e86db43e3f90e6cf83a0cbaea6f0f38e3cec3232598792f5c34d', 's52s': '85bfbc9740be07de979c9084a7cdd9ee8dd4b9a1a989fc9e4f62f7778302d50b', 's52t': 'a17c348cebc02f8db51a853c7d2ceb716924dc32809fc0250443b80763a5b0e3', 's52u': '34871b75651bccd685250bf64fb4c62a2c11739f60b1f4e62e59a7ef122a47d1', 's52v': 'a049663a2eb6cc312b3a1c4a0c7556ef08097e61df276baa81d053cd44269fd0', 's52w': '93a8cf7ec1764a2ffd18bb6bdc4ef49159cd15750432e70d0c1913d4423562f5', 's52x': '04b422d434bad239afdf5f1d954c649be676c9ce65ae559746d9745e5af63b21'}, '5.3': {'s53a': 'df3b6085741ce514455caac1aa4287c7597f6b4eb6af43ffd9b7e964caa8d489', 's53b': 'da25e28655ada37f2120b5551622dc59cfb88a105c0f86e9d663fc3d37e2c561', 's53c': 'a592cff6a0960189650512f2253990bb641f0558222af02fadc57458e8869a94', 's53d': '88bf59f6d81dd0a8b657ed8ee5cac8a406f172450373e87ff310ede924c5fbef', 's53e': '70f6ac730c86f1c1df8562604db65a377f7f5c784657ca2e01b2065d6ef9c147', 's53f': '87dc2d43e27b5375119ee9e4c9650d33b3b46b07d14cbc1e4a9a8c8cf630d134', 's53g': '14ad5a2fbdea74b8515b384900daa8d394225813263e6e45d974cb281dcabb6a', 's53h': 'ef07c4a584a319816ebb31147b4c506b9e7429e335aeb8ec9d73d12ba99b48b4', 's53i': 'd78e3e2e4276fd2dcf0a6a262bd9c1bc42c22f9198b11b3031732e89235bcb51', 's53j': '5a9bd1ad18ffec45b822ec6df3ccd7f5ca9b9dcf44dceebc97094be5cbacd151', 's53k': 'bfb40c60b60036f34cdd8b105131b479eb49670b14e749d8656e7e9a6b3457d1', 's53l': '852835a9acbb9d2b8214a139f6c57407f3a96199ff0f217fda8672f701c540b7', 's53m': 'a3860b3c8df8e43209c3d958ead7e8f9eeb482216b5a3426110c720433dcb480', 's53n': 'daad39805d348996fd8c5feeeccffe0a890f6ef44d015e5827a13bb6dde0f2d6'}, '5.4': {'s54a': '6af173a24fb704ea4331d09be7343aa7e9182abf17d31c698ab4c4a2628e0ad4', 's54b': '12f8aec42615c57ca9bc5638cfd261f4434d5adbff0ae83dc9f40afae044168d', 's54c': '78b66b89da365726083f0bc9bed82f7c3c0fd5e516bc5138ad1214543737992a', 's54d': '692f8daed1c3bb80e16a070d5012a1c260fa9eb872c006c0f8b4e3aa8d7e9bea', 's54e': '0d20d03aecbf5257602042fa47735572f5ecdf6bca52aaf8c8a522e4318b3333', 's54f': 'e9d4118eda1aca000a7bdadf906531601f85caa9e3c5e6581d7bb5e7ba33fa28', 's54g': 'cfe9389da50aace44f861411c6b90bd3c5066e8a7e5ffc8434ab5fdeab97ecc4', 's54h': '616159ffff5d0f7803583d65ac1c6957150aa97d56f95e8fba95eca85d707cef', 's54i': '29d714a33cc9f3fcf2e9a10f6e79a2eab764acca2a7d308d7459045144b48478', 's54j': '57552b807d513ab6a909fa135e7de801c0e406f48a767dcf87edb1a49a0168e6', 's54k': 'fb8860eb193b4d52a7e5814e92b81af324a4675250d07fb5115fd04774555234', 's54l': 'e30d20af79b95bbea7bdb96acbbc94512751665e1420dd8c1d9da19833e2702a', 's54m': '6d19df31c491e8fce3fbfd78334f2e444e04cec12bf278c64d6c9e439f58e41c', 's54n': '391416d6f275df651e653e76daac09d8f45bd30917a609e7437e25a7a5f10304', 's54o': 'a5dd23d67a2ee48a86100cf258d79e3732ef62b5fba350791a54c7cfac77341c', 's54p': 'e44a80d2fb09f3ecc576bfdf6c01c0974a901ea1dc0540e8087dfbb3e6da5b6b', 's54q': 'ca5b2bcc9f54826a8a823ebca75671c5357abd327f4c92fda3ba30f31877d792', 's54r': '7b91b7f2ca6184e72f3b94225d339297784d3a4186e2a370f51226f9965174c9', 's54s': '2ef9949e5bbc708ced5f08f6670a1f015a3f39b9c8429b37a688bd63fe134fb1', 's54t': 'a6703c7d6bbb49ba4c5040089f3cdca86a8138c5b9f6b8badbf18b4113e3225b'}, '5.5': {'s55a': '08562d0c1d4df20aa13fd17b9061b71bfe7c609fdc7f35805c2abb6c22cf65d2', 's55b': '0200ff88cd93352140f95bc190d672b6ee0d264272eb827fa6a1f2057d23abdd', 's55c': '37f061ded90fb0649d481dc007d1138add812d854493fcefd62e50ef151b4024', 's55d': '37138f118a8e29d7cef29eea6d0f77e5ec9d3d952eb9b49e63cd731285c7490d', 's55e': 'f674f073a13884d0a2ddf0f7725c3f6364ea91185d5551f8a0e9c445aa4ee5d2', 's55f': 'c5dd852bb7eaadfec715ec3105bc4a253de89b13deae5a613d986bfa6fa25606', 's55g': 'b2b3b57bc2fee5d62d8762f53bb46fce4ff8f63049851698e2b9d6e490817fa4', 's55h': '88dbb5a30762735334f33df8467660309632d8078573e15263e6bbb85e28edb5', 's55i': '69279f19160e9262311d3d8f77ecc1d6948ec9244438e01ddef7230f6efbedbe', 's55j': '9bad254a198e6cc6da7c6e2823161570dae0122d239e12740c5d78b00cb30af5', 's55k': '981b4900a4c5055fcfe850b5d7c0946e5fff305c5a4c4ff5fb481a7177eddc23', 's55l': 'c8532ea7ee7084eceda9846bb13c2b14663a740ae14f41278dff45f8c336c7f6', 's55m': '7b65e0393f460dc0d98d73c5fa6ec4708f95dcf04499b11bff4fb390f81314bb', 's55n': '92d1abb1559e55f542555bfdd474828ccb79c39f2e77ab244b678e88f31be7e1'}, '5.6': {'s56a': '7777d1a1ee916e742310860c9a44d776f669db18e2264223a72e70671b9aed56', 's56b': '56f607be32896ed9231547d8749f28c02edb8f6b66a2229d2bb5da817d674e53', 's56c': '617569e05308c368051f411ebaabddcc488c97d6b62c3c00bc215d7d4a4c89e4', 's56d': 'b3e7f4c4b047b717b776ad2d58e726a68a7c89962d2c11a325513d4affda6955', 's56e': 'e5f2b85d43281e0633ed36f31745dcac1ab0efd0991d0889f78510ad18ce9088', 's56f': '54476e785069e6abf4cc412d2770845a65ee6c789366023bdf93ee762bb5ad11', 's56g': '94b7e4ca53946ff2cd683f395d56eb3d907cbe6e503a2fbcca9aab6526b89c13', 's56h': 'ad06a7838107ca6a5c1ade52174916c555a2a2497b802bc18f420094df9b2e53'}}


CASES = {'chordplan': 'r52_aops', 'rootcycle': 'r52_aops', 'rosettes': 'r52_paper', 'integralsquare': 'r52_lean', 'fanloops': 'r52_hle', 'compressions': 'r52_hle', 'wireweights': 'r52_paper', 'nestings': 'r52_hle', 'slopeforms': 'r52_paper', 'squarering': 'r52_hle', 'eigenflag': 'r52_lean', 'anglecuts': 'r52_aops', 'cutedges': 'r52_paper', 'squaretracks': 'r52_lean', 'splitmass': 'r52_hle', 'holderframe': 'r52_aops', 'fieldcounts': 'r52_lean', 'reflectionpairs': 'r52_lean', 'prisms': 'r52_paper', 'relativebasis': 'r52_lean', 'weaklinks': 'r52_paper', 'conicchart': 'r52_aops', 'triadgap': 'r52_aops', 'firstreturn': 'r52_hle', 'cofactors': 'r52_paper', 'oddwindows': 'r52_lean', 'kernelorder': 'r52_lean', 'diagonaldata': 'r52_aops', 'multipliers': 'r52_hle', 'normorders': 'r52_paper', 'tails': 'r52_paper', 'boundarybarrier': 'r52_lean', 'sharedsums': 'r52_lean', 'responses': 'r52_hle', 'landings': 'r52_paper', 'resonance': 'r52_hle', 'twopencils': 'r52_aops', 'detsteps': 'r52_lean', 'colorcases': 'r52_lean', 'saddleclock': 'r52_hle', 'cubecases': 'r52_aops', 'quadraticlift': 'r52_leanb', 'signedlifts': 'r52_paperb', 'powerreserve': 'r52_aopsb', 'powerchart': 'r52_aopsb', 'nestedgaps': 'r52_leanb', 'crimps': 'r52_hleb', 'pixelproof': 'r52_hleb', 'sylowlabels': 'r52_leanb', 'midpointnets': 'r52_paperb', 'movingcuts': 'r52_paperb', 'jointarcs': 'r52_leanb', 'tangentslots': 'r52_paperb', 'poleframes': 'r52_hleb', 'carryjoins': 'r52_leanb', 'ceviancontact': 'r52_leanb', 'indexproof': 'r52_hleb', 'chordchart': 'r52_aopsb', 'waxbars': 'r52_hleb', 'gridorbits': 'r52_hleb', 'stopdeficit': 'r52_hleb', 'productstrip': 'r52_aopsb', 'stripproof': 'r52_paperb', 'squaremargin': 'r52_aopsb', 'orbitpolys': 'r52_leanb', 'pairing19': 'r52_paperb', 'conictransfer': 'r52_leanb', 'latticeex': 'r52_aopsb', 'compactimages': 'r52_leanb', 'roottallies': 'r52_paperb', 'conesplits': 'r52_paperc', 'rhombusreadout': 'r52_leanc', 'eulerpoint': 'r52_aopsc', 'signrows': 'r52_hlec', 'layerpacking': 'r52_leanc', 'liftorder': 'r52_aopsc', 'sidecredits': 'r52_paperc', 'jumporder': 'r52_leanc', 'gapcurves': 'r52_hlec', 'reflectedfeet': 'r52_aopsc', 'conjugatebound': 'r52_leanc', 'firefront': 'r52_paperc', 'chordfork': 'r52_aopsc', 'inversebrackets': 'r52_leanc', 'logtails': 'r52_hlec', 'jettransport': 'r52_paperc', 'ringlayers': 'r52_hlec', 'unitrows': 'r52_paperd', 'trailcodes': 'r52_hled', 'bisectorcode': 'r52_aopsd', 'stripdescent': 'r52_leand', 'squareplates': 'r52_hled', 'driftestimate': 'r52_leand', 'medianproof': 'r52_aopsd', 'middlescale': 'r52_paperd', 'returnratios': 'r52_leand', 'widthcheck': 'r52_hled', 'restrictedtype': 'r52_paperd', 'strengthening': 'r52_paperd', 'movingpole': 'r52_aopsd', 'sampledroots': 'r52_hled', 'foldedforces': 'r52_leand', 'secantbalance': 'r52_aopsd', 'turnbox': 'r52_aopse', 'celllemmas': 'r52_papere', 'stripsplice': 'r52_hlee', 'meshlemma': 'r52_papere', 'nestedtriple': 'r52_hlee', 'mellinbridge': 'r52_aopse', 'hornlift': 'r52_papere', 'tracegluing': 'r52_leane', 'badsplice': 'r52_hlee', 'fiberdescent': 'r52_leane', 'tracestability': 'r52_leane', 'cyclicweights': 'r52_aopsf', 'linetrail': 'r52_paperf', 'squarepath': 'r52_paperf', 'rollefork': 'r52_leanf', 'idealpath': 'r52_paperf', 'wordfork': 'r52_leanf', 'coverresolution': 'r52_leanf', 'factorcases': 'r52_leang', 'quotientrelay': 'r52_hleg', 'liftpencil': 'r52_leang', 'sectorreserve': 'r52_hleg', 'invariantchain': 'r52_paperg', 'evenfilter': 'r53_aopsd', 'diskgap': 'r53_hle', 'orbitextension': 'r53_leanc', 'porttorus': 'r53_hlee', 'rotatedmoments': 'r53_leand', 'turnaverages': 'r53_paper', 'ratioarchive': 'r53_aopse', 'phaseclock': 'r53_leanb', 'terminalrise': 'r53_hled', 'tracktrace': 'r53_paperd', 'doublecircle': 'r53_aopsc', 'signload': 'r53_paperc', 'geometricjoins': 'r53_lean', 'phaseedge': 'r53_hlee', 'mirrorread': 'r53_aopsc', 'quarticfield': 'r53_aops', 'pairedatoms': 'r53_paperb', 'logprobe': 'r53_hlee', 'cycleproduct': 'r53_leanb', 'shadowfour': 'r53_hlee', 'splicestart': 'r53_hlec', 'gapnecklace': 'r53_aopsd', 'shiftportrait': 'r53_paperc', 'uniformpivot': 'r53_aopsb', 'slackprofiles': 'r53_leanb', 'tracefold': 'r53_hleb', 'coverorder': 'r53_paper', 'signpass': 'r53_paper', 'activefloor': 'r53_aops', 'gapexchange': 'r53_lean', 'shiftmoment': 'r53_aops', 'splitnorm': 'r53_lean', 'waystock': 'r53_hled', 'diskchart': 'r53_paperc', 'coverradius': 'r53_aopsc', 'looprange': 'r53_hlec', 'wordimages': 'r53_leanc', 'ratioturn': 'r53_aops', 'diaglines': 'r53_hlec', 'slaborders': 'r53_paperc', 'titlerolls': 'r53_hle', 'listminor': 'r53_paperb', 'cellreturns': 'r53_hle', 'roundingmargins': 'r53_lean', 'viewslope': 'r53_paperb', 'neighbourroute': 'r53_paperd', 'reciprocalfit': 'r53_leand', 'smoothingtail': 'r53_aopsc', 'lastfixtures': 'r53_paperb', 'runvisits': 'r53_hled', 'boundarymodes': 'r53_leanb', 'branchchart': 'r53_hle', 'secantbranches': 'r53_leand', 'pedalbranch': 'r53_aopsb', 'seamslide': 'r53_hleb', 'cycliclayers': 'r53_aopsd', 'skewinventory': 'r53_paperd', 'welcome': 'r53_hleb', 'pairedtrace': 'r53_aopsb', 'diagonalstream': 'r53_leand', 'chordpeak': 'r53_aopse', 'dimerruns': 'r53_paperd', 'twistedslots': 'r53_leanc', 'arcphase': 'r53_hled', 'stripinduction': 'r53_hleb', 'primeextension': 'r53_aopsd', 'portmix': 'r53_paperd', 'pathbalance': 'r53_hled', 'twosidedmaxima': 'r53_leand', 'orthorecord': 'r53_aopse', 'tripleloss': 'r53_paperd', 'railorder': 'r53_hled', 'splitlaw': 'r53_paper', 'pathturn': 'r53_aopsd', 'cornerorder': 'r53_aopsd', 'auditpairs': 'r53_hlec', 'chainreflection': 'r53_leand', 'commonplane': 'r53_leanc', 'pentagonarea': 'r53_aopsf', 'productremainder': 'r53_aopsf', 'centroidpower': 'r54_aops', 'rolleladder': 'r54_lean', 'movingarc': 'r54_hle', 'hullchildren': 'r54_paper', 'mirrorheight': 'r54_aopsb', 'sowbalance': 'r54_hleb', 'orbitlifts': 'r54_leanc', 'dualgates': 'r54_paperc', 'antipodalcut': 'r54_aopsc', 'eulerchains': 'r54_aopsc', 'meanenvelope': 'r54_aopsc', 'chordleaders': 'r54_aopsc', 'foldedspectrum': 'r54_hlec', 'arrowbalance': 'r54_hlec', 'dirichletnoise': 'r54_hlec', 'throughbookings': 'r54_hlec', 'turntransport': 'r54_leand', 'wrapwindows': 'r54_leand', 'movingproducts': 'r54_leand', 'fifthrootgap': 'r54_leand', 'midpointmoments': 'r54_aopsd', 'sectorimplication': 'r54_aopsd', 'interceptareas': 'r54_aopsd', 'mirrorlemmas': 'r54_aopsd', 'conjugaterepair': 'r54_leane', 'rationalstride': 'r54_leane', 'cutdefect': 'r54_leane', 'chorddeficits': 'r54_leane', 'tripleorbits': 'r54_hled', 'twosidedchords': 'r54_hled', 'scaletangent': 'r54_hled', 'echopairs': 'r54_hled', 'ribbonquotient': 'r54_paperd', 'lateralstream': 'r54_hlee', 'interiordeficit': 'r54_aopse', 'tangentchain': 'r54_aopsf', 'quotientrepair': 'r54_leanf', 'unfilledset': 'r54_hlef', 'invertedprobes': 'r54_aopse', 'separatedrows': 'r54_paperd', 'neighborcaps': 'r54_leanf', 'phasepolicy': 'r54_hlee', 'centerreadings': 'r54_aopsf', 'collideraudit': 'r54_hlef', 'uniformslab': 'r54_paperd', 'reciprocalbalance': 'r54_aopsf', 'bisectorchain': 'r54_hlee', 'doubleclock': 'r54_leanf', 'trisectionwalk': 'r54_aopse', 'factorstream': 'r54_hlef', 'delayedrubbling': 'r54_paperd', 'kernelorders': 'r54_leanf', 'powerstrip': 'r54_aopsf', 'conormalphase': 'r54_hlee', 'contactratio': 'r54_aopsg', 'reflectedlevels': 'r54_aopsg', 'tracetransfer': 'r54_leang', 'taildiagonal': 'r54_leang', 'billetlevels': 'r54_hleg', 'rareeventloss': 'r54_hleg', 'sinefan': 'r54_aopsg', 'axisreuse': 'r54_aopsg', 'residuerows': 'r54_leang', 'pairedrows': 'r54_leang', 'activeblocks': 'r54_hleg', 'repairreports': 'r54_hleg', 'jointdeletion': 'r54_papere', 'attainableslopes': 'r54_papere', 'ratioinduction': 'r54_leanh', 'retractcounts': 'r54_leanh', 'arcbalance': 'r54_aopsh', 'steepcases': 'r54_aopsh', 'interlacegap': 'r54_papere', 'coefficientgrid': 'r54_papere', 'reciprocalpath': 'r54_leanh', 'shiftorders': 'r54_leanh', 'tangentsegments': 'r54_aopsh', 'complementexchange': 'r54_aopsh', 'companionremainder': 'r54_leani', 'primeoverlaps': 'r54_leani', 'palettewitness': 'r54_hleh', 'gridtransport': 'r54_hleh', 'coupledcharts': 'r54_leani', 'cubicenvelope': 'r54_leani', 'signedfactororbits': 'r54_hleh', 'cutoffbudget': 'r54_hleh', 'levelwindow': 'r54_aopsj', 'intervalweave': 'r54_aopsj', 'mixedslacks': 'r54_aopsj', 'sweepdescent': 'r54_aopsj', 'pulseaxes': 'r54_hlei', 'watershedsurvey': 'r54_hlei', 'windowedtrace': 'r54_hlei', 'spokepolicy': 'r54_hlei', 'forestoffers': 'r54_paperf', 'cosinechannels': 'r54_paperf', 'interiorremainders': 'r54_paperf', 'phaseobservations': 'r54_paperf', 'doublelift': 'r54_leanj', 'membershipfork': 'r54_leanj', 'reflectedsamples': 'r54_leanj', 'cycleweights': 'r54_leanj', 'fiberrelay': 'r55_aopsa', 'signalrotation': 'r55_hlea', 'stripeports': 'r55_paperb', 'chainlabels': 'r55_leana', 'cutbalance': 'r55_aopsa', 'panelbalance': 'r55_hlea', 'pondcalendar': 'r55_hlea', 'reciprocalband': 'r55_aopsa', 'clockwisemoment': 'r55_aopsa', 'contrastwiring': 'r55_hlea', 'signtubes': 'r55_leana', 'signglue': 'r55_papera', 'powerchord': 'r55_aopsb', 'peakbridges': 'r55_leanb', 'thirdrotation': 'r55_paperc', 'arcorder': 'r55_aopsb', 'anglesupport': 'r55_leanb', 'chordrecord': 'r55_aopsc', 'orbitwindows': 'r55_leanc', 'cornerbudget': 'r55_hleb', 'weekdayinterview': 'r55_hleb', 'foldcharts': 'r55_papere', 'endpointtest': 'r55_paperd', 'sharedcut': 'r55_leanc', 'twinbalance': 'r55_hleb', 'reflectedtip': 'r55_aopsc', 'scaledfibers': 'r55_leanc', 'splitremainder': 'r55_aopsc', 'cyclicbraids': 'r55_hlec', 'socketlayers': 'r55_hlec', 'middleunit': 'r55_aopsd', 'productline': 'r55_aopsd', 'rootledger': 'r55_aopsd', 'creasesteps': 'r55_hlec', 'affineleaves': 'r55_hlec', 'passingpairs': 'r55_aopsd', 'powerkernel': 'r55_leand', 'triplescales': 'r55_leand', 'waveorders': 'r55_leand', 'localresidue': 'r55_leand', 'busyinterval': 'r55_hled', 'unitframes': 'r55_leane', 'extremefilter': 'r55_leane', 'crossingbands': 'r55_paperg', 'scheduleduel': 'r55_paperg', 'heatcomposition': 'r55_hled', 'pairedchains': 'r55_hled', 'normtransfer': 'r55_leane', 'prefixroute': 'r55_aopse', 'tariffclasses': 'r55_paperh', 'layerbudget': 'r55_paperh', 'squarefit': 'r55_aopse', 'loggap': 'r55_aopse', 'claimwindows': 'r55_paperh', 'collapseprices': 'r55_paperi', 'differencepaths': 'r55_leanf', 'tailbridges': 'r55_hlee', 'mergecontrast': 'r55_leanf', 'sightlineposts': 'r55_hlee', 'loopfibers': 'r55_leanf', 'roundingcells': 'r55_hlee', 'borderfold': 'r56_aops', 'windowproof': 'r56_lean', 'interleavedrings': 'r56_hle', 'geometricbridge': 'r56_lean', 'samplebands': 'r56_paper', 'skewtorus': 'r56_hle', 'latticemount': 'r56_aops', 'gapcredit': 'r56_aops', 'altitudecircles': 'r56_lean', 'consentsurvey': 'r56_hle', 'circleloss': 'r56_paper', 'tilewalks': 'r56_paper', 'circlepull': 'r56_aopsb', 'digitroots': 'r56_leanb', 'movingwindows': 'r56_hleb', 'loadroute': 'r56_paperb', 'momentorder': 'r56_leanb', 'periodicforcing': 'r56_hleb', 'returnplay': 'r56_aopsb', 'chorderror': 'r56_aopsb', 'pathsigns': 'r56_leanb', 'integralreturns': 'r56_hleb', 'sectioncoupling': 'r56_paperb', 'mixbound': 'r56_paperb', 'linkedturns': 'r56_aopsc', 'tailpools': 'r56_hlec', 'foldchart': 'r56_aopsc', 'cevians': 'r56_leanc', 'starforests': 'r56_paperc', 'lastforecast': 'r56_paperc', 'lockedarcs': 'r56_hlec', 'contrastsectors': 'r56_hlec', 'proofsplit': 'r56_leanc', 'overlapseries': 'r56_paperc', 'pairedclasses': 'r56_aopsc', 'quarticbound': 'r56_leanc', 'tangentorder': 'r56_aopsd', 'budgetlemma': 'r56_aopsd', 'ramseyfiles': 'r56_leand', 'wordpairs': 'r56_leand'}


def r52_aops(spec):
    """Recompute source-independent decisions from variant and action data."""


    def check(a):
        import re
        from itertools import combinations, permutations, product
        from fractions import Fraction as F
        from functools import lru_cache
        from math import gcd, isqrt

        def nums(s):
            return tuple(map(int,re.findall('[0-9]+',s)))

        def chordplan(v, labels):
            edges={str(i)+str(j):1<<k for k,(i,j) in enumerate(combinations(range(10),2))}
            seed=sum(edges[z] for z in '01 12 23 34 45 56 67 78 89 09 03 13 35 39 57 58 59'.split())
            rules=[sum(edges[str(i)+str(j)] for i,j in combinations(r,2))
                   for r in combinations(range(10),4)]
            goals=edges['08']|edges['17']|edges[str(v)]
            def fresh(m):
                return {u for q in rules if (u:=q&~m) and not u&(u-1)}
            win=[]
            for i,l in enumerate(labels):
                x=edges[str(nums(l)[0])]
                assert x in fresh(seed)
                start=seed|x
                assert len(fresh(start))==8 and not goals&sum(fresh(start))
                states={start}
                # Prune only if neither any two goals in six nor all in seven
                # can be covered by the available remaining single steps.
                for depth in range(2,7):
                    states={m|u for m in states if bin(goals&~m).count('1')<=8-depth
                            for u in fresh(m)}
                assert all(any(m&g==g for m in states) for g in
                           (goals^t for t in edges.values() if t&goals))
                if any(goals&m==goals for m in states):
                    win.append(i)
                else:
                    assert any(goals&~m in fresh(m) for m in states)
            return win

        def cubecases(v, labels):
            triples=[tuple(map(int,str(t))) for t in (124,135,235,245,256,456,v)]
            # p[i] is the rank of x_i. The two original product comparisons
            # cancel positive common factors. Every remaining order is realizable.
            orders=[(0,)+p for p in permutations(range(1,7)) if p[0]<p[1]<p[2]]
            full=(1<<len(orders))-1
            masks={ij:sum(1<<k for k,p in enumerate(orders) if p[ij[0]]<p[ij[1]])
                   for ij in combinations(range(1,7),2)}
            table={}
            for i,p in enumerate(orders):
                outcome=tuple(max(t,key=p.__getitem__) for t in triples)
                table[outcome]=table.get(outcome,0)|(1<<i)
            assert len(table)==29 and len(orders)==120
            @lru_cache(None)
            def cost(S):
                if any(S&M==S for M in table.values()):
                    return 1
                return min(cost(S&M)+cost(S&~M) for M in masks.values() if S&M and S&~M)
            counts=[]
            for label in labels:
                M=masks[nums(label)]
                assert bin(M).count('1')==60
                assert all(len({outcome[j] for outcome,bits in table.items() if bits&side})>=2
                           for side in (M,full^M) for j in range(7))
                counts.append(cost(M)+cost(full^M))
            assert sorted(counts)==[33,35,36]
            return [i for i,c in enumerate(counts) if c<=33]

        def triadgap(v, labels):
            k=F(v,100)
            # The scaled roots x_i=a_i/sqrt(2) have sum 1, pair sum 1/4
            # and product u/2. Discriminant (u/4)*(1-27u).
            q=F(1,4)
            assert q*q-4*q**3==0 and (18*q-4)/2==F(1,4)
            h=F(1,27)
            good=[]
            for i,label in enumerate(labels):
                t=F(*nums(label))
                b,c=3-4*t*t,4+8*t
                assert 0<t<h and b>0 and c>0 and 3-4*h>0
                assert b+c*t==3+4*t+4*t*t
                # Clear the denominator. Slack is concave since -k*c<0.
                def slack(u):
                    return (F(3811,4000)-k*(u-h/2))*(b+c*u)-(3-4*u)
                assert -k*c<0
                if min(slack(0),slack(h))>=0:
                    good.append(i)
                else:
                    assert min(slack(h/100000),slack(h))<0
            return good

        def conicchart(v, labels):
            # The polar matrix has determinant 60.
            r=F(3*v+5*29-2*44,30)
            p=(29-3*r)/2
            q=(44-5*p)/3
            assert (2*q+5*r,2*p+3*r,5*p+3*q)==(v,29,44) and min(p,q,r)>0
            cond=(q*r,p*r,p*q)
            def medial(x):
                return tuple(sum(x)-2*t for t in x)
            target=tuple(sum(cond)-t for t in cond)
            u,w,z=p,q,-2*r
            D=medial((u,w,z))
            center=tuple(i*j for i,j in zip((u,w,z),D))
            assert sum(center) and all(D)
            good=[]
            for i,s in enumerate(labels):
                weights=medial(nums(s))
                assert all(weights)
                ok=len({F(a,b) for a,b in zip(weights,target)})==1
                transformed=[F(a,b) for a,b in zip(medial(center),weights)]
                x,y,t=transformed
                assert (x*y+y*t+t*x==0)==ok
                if ok:
                    good.append(i)
            return good

        solve={'chordplan':chordplan,'cubecases':cubecases,'triadgap':triadgap,
               'conicchart':conicchart}
        def diagonaldata(v,labels):
            good=[]
            C=F(4,315)
            for i,s in enumerate(labels):
                M,N,P,Q=map(int,re.findall('-?[0-9]+',s.replace('−','-')))
                H=F(-P,M)
                assert H>1 and N<0 and Q<0 and M>0 and N!=Q
                # a=A/cos(theta), b=B/cos(theta) in the sense A=a*c, B=b*c.
                A=-(H-1)/(2*Q)
                B=-(H-1)/(2*N)
                assert A*B==C*H and A+B==-2*C*P
                assert (A+B)/(2*A*B)==M
                assert -(H-1)/(2*B)==N and -(H-1)/(2*A)==Q
                # Perpendicular bisectors of AC, BD.
                d=A/C-1/A
                e=B/C-1/B
                x=(d+e)/4
                y2=C*(d-e)**2/(16*(1-C))
                assert x==4 and y2>0
                if 1+x*x+y2==F(v,311):
                    good.append(i)
            return good
        solve['diagonaldata']=diagonaldata
        def rootcycle(v,labels):
            edges=(24,32,40,50,90,54)
            m=[F(6)]
            for x in edges[:-1]:
                m.append(x/m[-1])
            assert m[-1]*m[0]==edges[-1]
            A=sum(m[::2])+(v-1)*m[0]
            B=sum(m[1::2])
            def point(t):
                return [(z*t if j%2==0 else z/t)/24 for j,z in enumerate(m)]
            t=F(1)
            s=B/(A*t)
            x,y=point(t),point(s)
            assert x!=y and min(x+y)>0 and max(x+y)<1
            for z in (x,y):
                assert all(576*z[j]*z[(j+1)%6]==edges[j] for j in range(6))
            assert sum(x)+(v-1)*x[0]==sum(y)+(v-1)*y[0]
            good=[]
            for i,label in enumerate(labels):
                a,b,c,d=(int(j)-1 for j in re.findall(r'[1-6]',label))
                assert a%2==b%2==0 and c%2==d%2==1
                test=lambda z:z[a]*z[b]+z[c]*z[d]
                # The two Laurent coefficients have the same ratio to those of H^2.
                ok=m[a]*m[b]*B**2==m[c]*m[d]*A**2
                assert ok==(test(x)==test(y))
                if ok:
                    good.append(i)
            return good
        solve['rootcycle']=rootcycle
        def holderframe(v,labels):
            w={(0,5):v,(3,5):5-v,(0,1):1,(0,3):4,(2,4):1,
               (0,2):4,(3,4):4,(1,4):1,(1,3):4}
            assert max(sum(t for e,t in w.items() if j in e) for j in range(6))<=16
            def positive(rows):
                H=[[F(0) for j in range(6)] for i in range(6)]
                for (i,j),t in list(w.items())+[(e,-2) for e in rows]:
                    H[i][i]+=t
                    H[j][j]+=t
                    H[i][j]-=t
                    H[j][i]-=t
                assert all(sum(r)==0 for r in H)
                for i in range(5):
                    if H[i][i]<=0:
                        return False
                    for j in range(i+1,5):
                        for k in range(i+1,5):
                            H[j][k]-=H[j][i]*H[i][k]/H[i][i]
                return True
            good=[]
            for i,s in enumerate(labels):
                pairs=[divmod(k,10) for k in nums(s)]
                assert sorted(w.get(e,0) for e in pairs)==[0,1,4]
                assert all(positive(t) for t in combinations(pairs,2))
                if positive(pairs):
                    good.append(i)
                else:
                    x=(9,4,14,5,7,1) if v==1 else (2,5,1,4,4,1)
                    gap=sum(t*(x[j]-x[k])**2 for (j,k),t in w.items())
                    assert gap<2*sum((x[j]-x[k])**2 for j,k in pairs)
            return good
        solve['holderframe']=holderframe
        def twopencils(v,labels):
            def fit(a,b,c):
                det=lambda x,y:x[0]*y[1]-x[1]*y[0]
                scale=(det(b,c),det(c,a),det(a,b))
                assert all(scale)
                vec=[(x*x-y*y,2*x*y) for x,y in (a,b,c)]
                U,V=(sum(t*j for t,j in zip(scale,co)) for co in zip(*vec))
                assert V
                u,w=1,F(-U,V)
                def line(p):
                    x,y=p
                    return 2*(u*x+w*y),2*(w*x-u*y),u*(x*x-y*y)+2*w*x*y
                x,y,z=line(a)
                h,i,j=line(b)
                P=((z*i-y*j)/(x*i-y*h),(x*j-z*h)/(x*i-y*h))
                for p in (a,b,c):
                    m,n,k=line(p)
                    assert k and m*P[0]+n*P[1]==k
                return w,P
            axis,point=fit((-5,3),(-2,4),(v,1))
            good=[]
            for i,s in enumerate(labels):
                p=tuple(map(int,re.findall('-?[0-9]+',s.replace('−','-'))))
                assert sum(t*t for t in p)==26
                direction,crossing=fit((2,1),(-1,3),p)
                if direction==axis and crossing!=point:
                    good.append(i)
            return good
        solve['twopencils']=twopencils
        def anglecuts(v,labels):
            word='aaabbb'+'ab'[v-1]+'abab'
            @lru_cache(None)
            def shape(s):
                return s.count('a'),s.count('b')
            @lru_cache(None)
            def costs(s):
                if len(s)==1:
                    return {frozenset()}
                return set().union(*(join(s,k) for k in range(1,len(s))))
            def join(s,k):
                u,t=s[:k],s[k:]
                pair=frozenset([tuple(sorted((shape(u),shape(t))))])
                return {a|b|pair for a in costs(u) for b in costs(t)}
            good=[]
            for i,label in enumerate(labels):
                k,=nums(label)
                a,b=costs(word[:k]),costs(word[k:])
                x,y=min(map(len,a)),min(map(len,b))
                assert 1+x+y==8
                best=min(map(len,join(word,k)))
                assert best in (6,7)
                if best==6:
                    local=min(1+len(l|r) for l in a for r in b if len(l)==x and len(r)==y)
                    assert local==6+(v==1)
                    good.append(i)
            return good
        solve['anglecuts']=anglecuts
        keys,labels=zip(*a['options'].items())
        answer=''
        for line in a['opening']:
            v=nums(line)[0]
            result=solve[a['name']](v,labels)
            assert len(result)==1
            answer+=keys[result[0]]
        assert len(answer)==2 and answer[0]!=answer[1]
        return answer
    return check(spec)


def r52_aopsb(spec):
    """Check candidate actions in the displayed order with no reference decisions."""


    def check(a):
        import re
        from fractions import Fraction as F
        from itertools import combinations, permutations, product
        from functools import lru_cache
        from math import gcd
        def nums(s):
            return tuple(map(int,re.findall('-?[0-9]+',s.replace('−','-'))))

        def powerchart(k,labels):
            valid={(x,y) for x,y in product(range(36),repeat=2)
                   if (x+3*y)%4==0 and (k*x+2*y)%9==0}
            assert len(valid)==36
            good=[]
            for i,s in enumerate(labels):
                a,b,c,d,e,f=nums(s)
                p,q,r,t=e-a,f-b,e-c,f-d
                det=p*t-q*r
                assert abs(det)==36
                image={((p*j+q*h)%36,(r*j+t*h)%36) for j,h in product(range(36),repeat=2)}
                assert len(image)==36 and all((x+3*y)%4==(k*x+2*y)%3==0 for x,y in image)
                if image==valid:
                    # The inverse sends every allowed exponent pair to integers.
                    assert all((t*x-q*y)%det==(p*y-r*x)%det==0 for x,y in valid)
                    good.append(i)
                else:
                    assert image-valid and valid-image
                    assert (k*p+2*r)%9
            return good
        solve={'powerchart':powerchart}
        def squaremargin(k,labels):
            from math import comb
            def nonnegative(c):
                # t=1+u on the right ray. On [0,2] use t=2u/(1+u)
                # and clear (1+u)^6. All coefficients must be nonnegative.
                if k==1:
                    return all(sum(c[i]*comb(i,d) for i in range(d,7))>=0 for d in range(7))
                assert k==2
                return all(sum(c[i]*2**i*comb(6-i,d-i) for i in range(d+1))>=0 for d in range(7))
            good=[]
            for i,label in enumerate(labels):
                j,=nums(label)
                assert j in (1,3)
                def D(t):
                    q=1+t**j
                    return q*q-(1+3*t*t)*q+4*t**3
                left=[0]*7  # 4t^3-q^2
                left[3]=4
                left[0]-=1
                left[j]-=2
                left[2*j]-=1
                rem=left.copy()
                rem[3]-=8  # -D = -q^2+(1+3t^2)q-4t^3
                for n in (0,j):
                    rem[n]+=1
                    rem[n+2]+=3
                quotient=[0]*7
                for n in range(6,1,-1):
                    b=quotient[n-2]=rem[n]
                    rem[n]-=b
                    rem[n-1]+=2*b
                    rem[n-2]-=b
                assert not any(rem)
                for t in range(7):
                    assert sum(z*t**d for d,z in enumerate(quotient))*(t-1)**2==-D(t)
                    assert (1-4*t**3+3*t**4)==(t-1)**2*(3*t*t+2*t+1)
                # Either the vertex is below the feasible endpoint everywhere,
                # or the unconstrained minimum is already nonnegative.
                if nonnegative(left) or nonnegative(quotient):
                    good.append(i)
                else:
                    t=next(t for t in (F(1,4),F(3)) if (t>=1 if k==1 else t<=2) and D(t)>0)
                    assert (t>=1 if k==1 else t<=2)
                    q=1+t**j
                    assert q*q>4*t**3 and D(t)>0
                    assert (q-1)**2+3*t*t-4*t**3<(1-1/q)*(q*q-4*t**3)
            return good
        solve['squaremargin']=squaremargin
        def powerreserve(k,labels):
            def rank(rows):
                basis={}
                for t,a,b in rows:
                    x=[F(0)]*12
                    x[2*a:2*a+2]=[F(1),F(t)]
                    x[2*b:2*b+2]=[F(-1),F(-t)]
                    for j in range(12):
                        z=x[j]
                        if not z:
                            continue
                        if j not in basis:
                            basis[j]=[v/z for v in x]
                            break
                        x=[v-z*w for v,w in zip(x,basis[j])]
                return len(basis)
            start=[(2,0,4),(2,2,3),(1,3,4),(2,1,3),(0,4,5),(0,0,3),(3,k,5)]
            spare=[(1,0,5),(2,2,4),(0,2,3),(0,1,4),(0,0,4),(1,0,3),(2,1,5)]
            assert rank(start)==7
            good=[]
            for i,s in enumerate(labels):
                t,z=nums(s)
                taken=start+[(t,z//10,z%10)]
                assert rank(taken)==8
                wins=[p for p in combinations(spare,2) if rank(taken+list(p))==10]
                assert wins and all(rank(taken+[p])<10 for p in spare)
                if all(any(all(t!=b for t,_,_ in p) for p in wins) for b in range(3)):
                    good.append(i)
                else:
                    # Even using every surviving lemma together leaves an affine mode.
                    allowed=taken+[p for p in spare if p[0]!=0]
                    assert rank(allowed)<10
                    assert all(t==2 or (3-k not in (u,v)) for t,u,v in allowed)
            return good
        solve['powerreserve']=powerreserve
        def productstrip(k,labels):
            R=4-F(1,4**k)
            lo,mid,hi=([4630,4700,4880] if k==2 else [4988,4992,4993])
            lo,mid,hi=(F(v,10000) for v in (lo,mid,hi))
            def S(h):
                return 3/(1-h*h)
            def second(h):
                x=S(h)
                return (x*x*(4-x))**2*3**(3*k-4)
            assert 0<lo<mid<hi<F(1,2)
            assert S(mid)<R<S(hi) and second(mid)<R**3<second(lo)
            def bound(h,d):
                return 1-3*h*h+d*2*h**3
            sign=1 if k==2 else -1
            y,z=S(mid)*(1-sign*mid)/3,S(mid)*(1+sign*2*mid)/3
            assert y>0 and z>0 and 2*y+z==y*y+2*y*z==S(mid)
            witness=27*y*y*z/S(mid)**3
            assert witness==bound(mid,sign)
            good=[]
            for i,s in enumerate(labels):
                a,b=nums(s)
                assert b-a==510
                if a<=1000*bound(hi,-1) and 1000*bound(lo,1)<=b:
                    good.append(i)
                else:
                    assert not a<=1000*witness<=b
            return good
        solve['productstrip']=productstrip
        def latticeex(k,labels):
            r=8
            good=[]
            for i,label in enumerate(labels):
                a,=nums(label)
                u=F(a,2)
                d=a*a-12*r*r
                from math import isqrt
                assert d>0 and isqrt(d)**2==d
                v,w=F(a+isqrt(d),2),F(a-isqrt(d),2)
                possible=False
                for v1,w1 in ((v,w),(w,v)):
                    s=u+v1+w1
                    assert s==3*u and u*v1*w1==s*r*r and min(u,v1,w1)>0
                    b,c=u+w1,u+v1
                    assert all(z.denominator==1 for z in (u,v1,w1,b,c))
                    # Compute C by projecting onto AB via the cosine law.
                    run=(b*b+c*c-a*a)/(2*c)
                    x=u-run
                    y=r-2*s*r/c
                    assert (x-u)**2+(y-r)**2==b*b and (x+v1)**2+(y-r)**2==a*a
                    # Weighted barycentric coordinates give I and J independently.
                    assert a*u-b*v1+c*x==0 and (a+b)*r+c*y==0
                    assert (-a*u-b*v1+c*x)/(-a+b+c)==-2*u
                    assert ((-a+b)*r+c*y)/(-a+b+c)==-2*r
                    possible|=(x*k).denominator==(y*k).denominator==1
                if possible:
                    good.append(i)
            return good
        solve['latticeex']=latticeex
        def chordchart(k,labels):
            def mul(P,Q):
                a,b,c,d=P
                e,f,g,h=Q
                return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
            M=(1,0,0,1)
            for x,y,z in ((-2,-1,3),(-1,-3,7),(3,-2,5),(k,1,5)):
                assert x*x+y*y<z*z
                R=y,x-z,x+z,-y
                s=x*x+y*y-z*z
                assert mul(R,R)==(s,0,0,s)
                M=mul(R,M)
            good=[]
            for i,label in enumerate(labels):
                a,b,c=nums(label)
                H=a,b,-c,b
                inv=b,-b,c,a
                det=b*(a+c)
                assert det>0 and mul(H,inv)==(det,0,0,det)
                p,q,r,s=mul(mul(H,M),inv)
                if q==r==0 and p*s>0 and F(p,s)>1:
                    good.append(i)
                else:
                    assert q or r
            return good
        solve['chordchart']=chordchart
        keys,labels=zip(*a['options'].items())
        answer=''
        for line in a['opening']:
            result=solve[a['name']](nums(line)[0],labels)
            assert len(result)==1
            answer+=keys[result[0]]
        assert len(answer)==2 and answer[0]!=answer[1]
        return answer
    return check(spec)


def r52_aopsc(spec):
    """Independent checks on the options and changed premise only."""


    def check(a):
        from fractions import Fraction as F
        from math import gcd,isqrt
        from itertools import combinations,permutations,product
        from functools import lru_cache
        import re

        def nums(s):
            return tuple(map(int,re.findall('-?[0-9]+',s.replace('−','-'))))

        def root(q):
            a,b=isqrt(q.numerator),isqrt(q.denominator)
            assert F(a*a,b*b)==q
            return F(a,b)

        def chordfork(v,labels):
            R2=F(*v)
            t=F(2,5)
            h=1-t
            d=root(1-4*t*h*R2)
            good=[]
            candidates=[]
            for k in ((1+d)/2,(1-d)/2):
                assert k*(1-k)==t*h*R2
                if not 0<k<h:
                    continue
                for f in (k/h,(t-k)/h):
                    z=(1+f)/2  # R cos gamma
                    assert z*z<R2 and f>0 and f!=1
                    assert f*f+t*t*R2-2*f*t*z==k*k
                    assert (1-t)*t*R2==k*(1-k)
                    # Dot products and positive sines decide theta=2 gamma.
                    doubled=(f-t*z)/k==2*z*z/R2-1 and t*R2==2*k*z
                    # R cos(gamma-theta/2)=cos(theta/2), after
                    # division by cos(theta/2) and rationalizing the half angle.
                    other=z+t*(R2-z*z)/(k+f-t*z)==1
                    assert doubled!=other
                    candidates.append((f,doubled))
                    if 3*f<1:
                        good.append([j for j,s in enumerate(labels) if s.startswith('Retain')==doubled])
            assert len(good)==1 and len(candidates)==2 and len({u for f,u in candidates})==2
            return good[0]

        solve={'chordfork':chordfork}
        def reflectedfeet(v,labels):
            def plus(x,y):
                return x[0]+y[0],x[1]+y[1]
            def scale(k,x):
                return k*x[0],k*x[1]
            def sub(x,y):
                return plus(x,scale(-1,y))
            def mul(x,y):
                return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
            def conj(x):
                return x[0],-x[1]
            def norm(x):
                return mul(x,conj(x))[0]
            def inv(x):
                return scale(1/norm(x),conj(x))
            def cross(x,y):
                return mul(conj(x),y)[1]
            a=(F(1,2),F(3,2))
            B,C=(F(-1),F(0)),(F(1),F(0))
            def foot(X):
                d=sub(a,X)
                return sub(X,scale(mul(X,conj(d))[0]/norm(d),d))
            E,Ft=foot(C),foot(B)
            q=mul(plus(E,Ft),inv(sub(E,Ft)))
            assert norm(q)==F(2,5)
            d=(F(3),F(-1))
            assert sub(mul(sub(q,E),sub(q,E)),mul(sub(C,E),sub(C,E)))==scale(F(3,50),mul(d,d))
            assert sub(mul(sub(q,Ft),sub(q,Ft)),mul(sub(B,Ft),sub(B,Ft)))==scale(F(3,50),mul(d,d))
            assert all(cross(sub(q,r),d) for r in (E,Ft))
            values={'neither':norm(q)}
            for name,e,f,b,c in [('first',E,Ft,B,C),('second',Ft,E,C,B)]:
                s=norm(sub(c,e))
                delta=sub(e,f)
                H=sub(mul(delta,delta),mul(sub(b,f),sub(b,f)))
                D=norm(H)-s*s
                assert D
                z=scale(-2/D,sub(mul(conj(H),delta),scale(s,conj(delta))))
                assert plus(mul(H,z),scale(s,conj(z)))==scale(-2,delta)
                w=inv(z)
                assert norm(w)>s and cross(w,sub(c,e)) and cross(w,delta)
                values[name]=norm(plus(e,w))
            k,=v
            return [i for i,s in enumerate(labels) if k<25*values[s.split()[1]]<k+1]
        solve['reflectedfeet']=reflectedfeet
        def liftorder(v,labels):
            w,=v
            base={5,13,17,131,443,1021,4421,17681}
            options=(w,469006207)
            for p in base|set(options):
                assert p>1 and 2016%p and all(p%j for j in range(2,isqrt(p)+1))
            def rounds(eligible,S):
                # Simultaneous and earlier proof moduli have to pass Claim 1.
                # All ten steps must be used to prove either target.
                for block in combinations(sorted(eligible-S),2):
                    # Also discard an early choice that permanently prevents
                    # an unstarted mandatory prime from passing the same test.
                    if all((p-1)%gcd(p*(p-1),q*(q-1))==0
                           for p in block for q in S|set(block) if p!=q) and all(
                           (p-1)%q for p in block for q in eligible-S-set(block)):
                        yield S|set(block)
            good=[]
            for i,label in enumerate(labels):
                a,b=nums(label)
                start={a,b}
                assert start in list(rounds(base,set()))
                second=list(rounds(base,start))
                assert len(second)==1
                third=list(rounds(base,second[0]))
                assert len(third)==6
                feasible=[]
                for p in options:
                    # The fourth round must include p, so the fifth can lift p.
                    # p divides no earlier q-1, so lifting keeps every agreement.
                    assert all((q-1)%p for q in base)
                    allowed=base|{p}
                    possibilities=set()
                    for S in third:
                        for T in rounds(allowed,S):
                            if p not in T:
                                continue
                            q,=allowed-T
                            if all((q-1)%gcd(q*(q-1),u*(u-1))==0 for u in T):
                                possibilities.add(frozenset(S))
                    assert possibilities
                    feasible.append(possibilities)
                if feasible[0]&feasible[1]:
                    assert len(feasible[0]&feasible[1])==1
                    good.append(i)
            return good
        solve['liftorder']=liftorder
        def eulerpoint(v,labels):
            t=F(*v)
            # A unit-circumradius isosceles witness with sin(A/2)=z.
            z=(1-root(1-2*t))/2
            assert 0<z<F(1,2)
            y=2*z*z-1
            assert 4*z*z*(1-z*z)+y*y==1
            I=(z+y)/(1+z)
            H=1+2*y
            assert I-y==t
            extremal=4*(1+z)**2*(1-z*z)
            def gram(L):
                p=L+t*t+4*t
                return 9-4*L+2*p,1-2*t,3-p/2+3*t
            assert gram(extremal)==(H*H,I*I,H*I)
            good=[]
            for i,s in enumerate(labels):
                lam=F(*nums(s))
                c=(2+lam)/6
                def gap(L):
                    a,b,d=gram(L)
                    return c*c*a+b-2*c*d
                slope=gap(F(1))-gap(F(0))
                assert slope<0
                upper=-gap(F(0))/slope
                assert extremal<=upper<4+4*t+3*t*t
                assert gap(extremal)==(c*H-I)**2
                if upper==extremal:
                    good.append(i)
            return good
        solve['eulerpoint']=eulerpoint
        keys,labels=zip(*a['options'].items())
        answer=''
        for s in a['opening']:
            indices=solve[a['name']](nums(s),labels)
            assert len(indices)==1
            answer+=keys[indices[0]]
        assert len(answer)==2 and len(set(answer))==2
        return answer
    return check(spec)


def r52_aopsd(spec):
    # Recompute from premises and option text, independently of the recorded key.

    def check(a):
        from fractions import Fraction as F
        from itertools import combinations, permutations, product
        from functools import lru_cache
        from math import isqrt
        import re
        def nums(s):
            return tuple(map(int,re.findall('-?[0-9]+',s.replace('−','-'))))

        def movingpole(p,labels):
            # A witness to the three source identifications before chart changes.
            U,V,W=(F(4,5),F(3,5)),(F(-3,5),F(4,5)),(0,-1)
            plus=lambda a,b:tuple(x+y for x,y in zip(a,b))
            dot=lambda a,b:sum(x*y for x,y in zip(a,b))
            times=lambda s,a:tuple(s*x for x in a)
            inv=lambda a:times(F(1,dot(a,a)),a)
            R=plus(U,V)
            A,B,P=(-3,-1),(2,-1),(F(-1,2),F(-7,2))
            M,N=times(F(1,2),A),times(F(1,2),B)
            assert inv(N)==plus(U,W) and inv(M)==plus(V,W)
            assert inv(P)==times(dot(R,inv(M))/dot(R,R),R)
            assert dot(P,M)==dot(M,M) and dot(P,N)==dot(N,N)
            coords={'D(V+W)':inv(P),'U+W':plus(U,W),'V+W':plus(V,W)}
            roots=[(inv(P),inv(N),inv(M)).index(coords[v[5:-1]])+1 for v in labels]
            assert set(roots)=={1,2,3}
            extra={'A':14,'B':15}[p[-2]]
            pairs=[frozenset(divmod(z,10)) for z in (1,2,3,4,5,12,13,24,35,extra)]
            @lru_cache(None)
            def win(S,e,bars):
                if len(S)==6:return True
                return sum(1 for f in pairs if e&f and f-S and win(S|f,f,bars))>bars
            def replies(k):
                e=pairs[k-1]
                assert win(e,e,0)
                return [f for f in pairs if e&f and f-e and win(e|f,f,1)]
            good=[replies(k) for k in roots]
            assert sorted(map(len,good))==[0,1,2]
            assert len({sum(bool(f&e and f-e) for f in pairs)for e in pairs[1:3]})==1
            return [j for j,q in enumerate(good) if len(q)>1]

        def medianproof(p,labels):
            def real(s):
                x,y,z=s
                return min(s)>0 and (x+y-z)**2<4*x*y
            def rad(t):
                assert real(t)
                q=tuple((2*sum(t)-3*x)//9 for x in t)
                assert all(9*y==2*sum(t)-3*x for x,y in zip(t,q)) and real(q)
                return q
            rows=[(84,168,36,49,103,178),(132,27,102,78,162,102),nums(p)]
            qs=tuple(rad(x[:3])+rad(x[3:]) for x in rows)
            def merge(s,i,j):
                return tuple(z for k,z in enumerate(s) if k not in (i,j))+(2*(s[i]+s[j]),)
            def costs(s):
                if len(s)==1:
                    yield s[0]
                else:
                    for pair in combinations(range(len(s)),2):
                        yield from costs(merge(s,*pair))
            opts=[tuple(ord(ch)-97 for ch in re.findall(r'\b[a-f]\b',s))for s in labels]
            assert sorted(sum(opts,()))==list(range(6))
            values=[]
            for pair in opts:
                after=tuple(merge(q,*pair)for q in qs)
                # Every single row is possible. One fixed full tree for all rows is impossible.
                trees=tuple(tuple(costs(x))for x in after)
                assert max(map(min,trees))<=1264<min(map(max,zip(*trees)))
                v=[max(min(costs(merge(x,*p)))for x in after)for p in combinations(range(5),2)]
                values.append(min(v))
            assert sorted(values)[1]==1284
            assert min(values)<=1264
            return [i for i,v in enumerate(values)if v<=4*316]

        def secantbalance(p,labels):
            h2=F(*nums(p))
            good=[]
            for j,s in enumerate(labels):
                t=F(*nums(s))
                L2=h2*(1+t)**2
                delta=2*(1-L2)-t*t
                if delta<0 or delta>=t*t or not 0<L2<=1:continue
                # Exact arithmetic in Q[d] / (d^2-delta). Write vertical coordinates in units of L.
                if delta==0:
                    x=y=(t/2,0)
                else:
                    x,y=(t/2,F(1,2)),(t/2,F(-1,2))
                unit=(F(1),F(0))
                def add(a,b):return a[0]+b[0],a[1]+b[1]
                def neg(a):return -a[0],-a[1]
                def mul(a,b):return a[0]*b[0]+delta*a[1]*b[1],a[0]*b[1]+a[1]*b[0]
                def div(a,b):
                    z=mul(a,(b[0],-b[1]))
                    n=b[0]**2-delta*b[1]**2
                    return z[0]/n,z[1]/n
                def pos(v):return v[0]>0 and v[0]**2>delta*v[1]**2
                def norm(a,b):return add(mul(a,a),mul((L2,0),mul(b,b)))
                q,v=div(unit,add(unit,neg(x))),div(unit,add(unit,neg(y)))
                p0,u=mul(neg(y),q),mul(x,v)
                S,T=norm(u,v),norm(p0,q)
                assert pos(add(S,neg(unit))) and pos(add(T,neg(unit)))
                assert add(div(add(S,neg(unit)),add(S,unit)),div(add(T,neg(unit)),add(T,unit)))==(t,0)
                assert div(q,add(T,neg(p0)))==div(v,add(S,u))==(1/(1+t),0)
                assert mul(add(u,neg(S)),q)==mul(v,add(p0,neg(unit)))
                assert mul(add(p0,T),v)==mul(q,add(u,unit))
                for b in (unit,neg(unit)):
                    assert pos(add(mul(add(u,b),q),neg(mul(add(p0,b),v))))
                good.append(j)
            return good

        def bisectorcode(p,labels):
            r,=nums(p)
            H,L=2*r,isqrt(1+3*r*r)
            assert L*L==1+3*r*r and r>1
            def record(U,k):
                assert L<abs(U)<=H
                w=1+F(U+1,r*r)  # z^2
                b=w/2
                zd=(r*r*(1-w)**2-1-w)/2
                assert 0<w<4 and w!=1 and zd>w/2 and zd*zd<=w
                S=b-zd
                assert S<0 and S==F(3*r*r+1-U*U,2*r*r)
                # Reduce both ratios (16),(17) modulo the quadratic for a,c.
                total,prod=S+2-b,S*S/(2*b)
                assert total>0 and total**2>=4*prod
                h=1-2*b
                assert (2*h+4*b)*S*S==4*b*prod
                assert h*h*(1-r*r)-2*S*h-8*b*S+4*b*total==0
                return 4*S-k*b
            good=[]
            for j,s in enumerate(labels):
                u,c=nums(s)
                assert u==4 and c<0
                target=F(c,4)
                for endpoint in (F(H),F(-H),F(H+L,2),F(-H-L,2)):
                    record(endpoint,-c)
                if abs(target)<H-L:
                    x=(H+L+target)/2
                elif 2*L<abs(target)<2*H:
                    x=target/2+min(abs(target)/2-L,H-abs(target)/2)/2
                else:
                    good.append(j)
                    continue
                y=target-x
                assert x!=y and record(x,-c)==record(y,-c)
            return good

        solver=locals()[a['name']]
        answers=[]
        for p in a['opening']:
            winners=solver(p,list(a['options'].values()))
            assert len(winners)==1
            answers.append(list(a['options'])[winners[0]])
        assert len(set(answers))==2
        return ''.join(answers)
    return check(spec)


def r52_aopse(spec):
    """Three analytic induction checks, using no stored answer or assessor data."""
    def check(a):
        from fractions import Fraction as F
        from itertools import product,combinations
        from re import fullmatch
        ctx='\n'.join([a.get('problem',''),*a.get('history',[])])
        def ladder(p,offers):
            b=int(fullmatch(r'The middle parameter is b=(\d+)\.',p)[1])
            if ctx.strip():
                assert 'c=3 and a=b+9' in ctx and '4H_(n+2)−4(p−1)H_(n+1)+(p−1)²H_n' in ctx
            a0,c=b+9,3
            P,Q,R=a0+b+c,a0*b+b*c+c*a0,a0*b*c
            def H(n):
                return F(sum(x*x*(y**(n+3)-z**(n+3)) for x,y,z in [(a0,b,c),(b,c,a0),(c,a0,b)]),
                         (a0-b)*(b-c)*(c-a0))
            h,i,j=map(H,range(3))
            assert (h,i,j)==(Q,P*Q-R,(P*P-Q)*Q-P*R)
            assert H(3)==P*j-Q*i+R*h
            out=[]
            for key,v in offers:
                s=int(fullmatch(r'First prove H_\(n\+1\)≥(\d+)H_n\.',v)[1])
                u=i-s*h
                assert u>0
                def seed(t):return j-s*i-t*u
                # Apply the actual recurrence to each ray of the nonnegative induction cone.
                def rays(t):
                    ret=[]
                    for x,y,z in ((1,0,0),(0,1,0),(0,0,1)):
                        B=s*x+y
                        C=s*B+t*y+z
                        D=P*C-Q*B+R*x
                        step=(B,C-s*B,D-s*C-t*(C-s*B))
                        final=4*C-4*(P-1)*B+(P-1)**2*x
                        ret.append((min(step),final))
                    return ret
                assert seed(b)>0 and all(m>=0 for m,g in rays(b))
                # The middle ray forces a lower bound for any real t, the seed forces an upper bound.
                low=max(F(0),F(P-1-s))
                high=(j-s*i)/u
                assert seed(high)==0 and rays(low)[1][1]==0 and rays(low-1)[1][1]==-4
                if low>high:
                    assert seed(low)<0
                else:
                    assert seed(low)>=0 and all(min(z)>=0 for z in rays(low))
                    out.append(key)
            return out

        def box(p,offers):
            orient=fullmatch(r'Use the (horizontal|vertical) component as U and the (horizontal|vertical) component as V\.',p)
            assert orient[1]!=orient[2]
            if ctx.strip():
                assert '(12,0)' in ctx and '12−t(u+v)' in ctx and '≤30' in ctx and '≤1/3' in ctx
            wx,wy=(3,1) if orient[1]=='horizontal' else (1,3)
            out=[]
            for key,v in offers:
                a0,b=map(int,fullmatch(r'Center the induction at \((\d+),(\d+)\)\.',v).groups())
                r,s=abs(12-a0),abs(b)
                constraints=[(-1,0,-r),(0,-1,-s)]
                first=[r,s]
                # At t=1/3 impose both signs for both coordinates at all four corners.
                # At t=0 the image is the seed. Each intermediate image is affine in t.
                for i,j,l in product((-1,1),repeat=3):
                    errors=[(-i,-j,36-4*a0-b),(i,-j,a0-4*b)]
                    for z,(u,w,d) in enumerate(errors):
                        first[z]=max(first[z],F(l*(d+u*r+w*s),3))
                        constraints.append((l*u-3*(z==0),l*w-3*(z==1),-l*d))
                assert max(3*first[0]+first[1],first[0]+3*first[1])<=15
                # The polyhedron is bounded below in both coordinates and the objective
                # is strictly increasing. Its minimum is attained at a vertex.
                corners=set()
                for (i,j,k),(x,y,z) in combinations(constraints,2):
                    D=i*y-j*x
                    if not D:continue
                    R,S=F(k*y-j*z,D),F(i*z-k*x,D)
                    if all(a*R+b0*S<=c for a,b0,c in constraints):
                        corners.add((R,S))
                assert corners
                if min(2*(wx*R+wy*S) for R,S in corners)<=30:out.append(key)
            return out

        def bridge(p,offers):
            h=int(fullmatch(r'The outside weight in the second operator uses h=(\d+)\.',p)[1])
            if ctx.strip():
                assert 'f(y/x⁴)⁴' in ctx and 'f(y/x²)^12' in ctx and 'x^(−h)' in ctx
            # Sharp powers of t/(1+t^2) at zero and infinity are +1 and -1.
            def ends(m,a,k,u):
                # y=x^k t. End exponents of x^a f(x) integral f(t)^m y^u dt/t.
                assert m+u>0 and -m+u<0
                return (a+1+k*u,a-1+k*u)
            init=ends(4,0,4,3)[0],ends(4,0,4,-3)[1]
            assert init[0]>=11 and init[1]<=-11
            one=ends(12,-h,2,11)[0],ends(12,-h,2,-11)[1]
            out=[]
            for key,v in offers:
                q=int(fullmatch(r'Start the induction with q=(\d+)\.',v)[1])
                assert -4<=q<=4 and one[1]<=q<=one[0]
                above,below=ends(4,0,4,q)
                # Exact upper and lower inequalities on the one real intermediate exponent.
                # L applied to the power must be O(x^q) at both ends as well.
                zero,inf=ends(12,-h,2,0)
                low,high=F(q-zero,2),F(q-inf,2)
                assert low<=high and low<12 and high>-12
                left,right=max(low,below),min(high,above)
                if left<=right and left<12 and right>-12:
                    s=F(max(-12,left)+min(12,right),2)
                    z,t=ends(12,-h,2,s)
                    assert z>=q>=t and below<=s<=above
                    out.append(key)
                else:
                    assert high<below or low>above or right<=-12 or left>=12
            return out
        offers=list(a['options'].items())
        method={'First':ladder,'Center':box,'Start':bridge}[offers[0][1].split()[0]]
        labels=[]
        for p in a['opening']:
            (letter,)=method(p,offers)
            labels.append(letter)
        assert len(labels)==len(set(labels))==2
        return ''.join(labels)
    return check(spec)


def r52_aopsf(spec):
    """Recover both proof choices using only each visible opening and the proposed first actions."""
    def check(a):
        from functools import lru_cache
        from itertools import combinations_with_replacement,product
        from re import fullmatch
        ctx='\n'.join([a.get('problem',''),*a.get('history',[])])
        options=a['options']
        if a['opening'][0].startswith('The second factor'):
            if ctx.strip():
                assert 'u=(−5,3,2)' in ctx and 'M(8,−8,0)=A' in ctx and 'at most four' in ctx
            # Twice the displayed index coordinates and 16 times the exponent of A.
            # These scales exactly represent every possible line through depth four.
            def point(s):return tuple(2*int(c.replace('−','-')) for c in s.split(','))
            U=point('−5,3,2')
            V=[point(fullmatch(r'The second factor uses v=\(([^)]+)\)\.',s)[1]) for s in a['opening']]
            @lru_cache(None)
            def images(line):
                x,y,z,t=line
                rot=[(x,y,z,t),(y,z,x,t),(z,x,y,t)]
                perm=rot+[(b,a,c,16-q) for a,b,c,q in rot]
                return frozenset(perm+[(-a,-b,-c,16-q) for a,b,c,q in perm])
            def mean(x,y):
                assert all((a+b)%2==0 for a,b in zip(x,y))
                return min(images(tuple((a+b)//2 for a,b in zip(x,y))))
            @lru_cache(None)
            def join(x,y):
                # Simultaneous symmetry commutes with averaging. Fix the first representative.
                return frozenset(mean(x,z) for z in images(y))
            initial=point('8,−8,0')+(16,)
            base=min(images(initial))
            @lru_cache(None)
            def targets(x):
                return [frozenset(z[3]for z in images(x)if z[:3]==t)for t in [U,*V]]
            winners=[[],[]]
            for k,s in options.items():
                left,right=fullmatch(r'Pair M\(([^)]+)\) with M\(([^)]+)\)\.',s).groups()
                first,second=[next(z for z in images(initial) if z[:3]==point(row)) for row in (left,right)]
                new=mean(first,second)
                assert new!=base
                seen=[set(),set(),set()]
                joint=[set(),set()]
                def grow(state):
                    W=[set().union(*row) for row in zip(*(targets(x) for x in state))]
                    for i,z in enumerate(W):seen[i].update(z)
                    for i in range(2):joint[i].update(product(W[0],W[i+1]))
                    if len(state)==5:return
                    nxt=set().union(*(join(x,y)for x,y in combinations_with_replacement(state,2)))
                    for z in nxt.difference(state):grow(state+(z,))
                grow((base,new))
                assert all(seen)
                for j,pairs in enumerate(joint):
                    if any(x+y==16 for x,y in pairs):winners[j].append(k)
                    else:assert all(x+y!=16 for x,y in pairs)
            images.cache_clear()
            join.cache_clear()
            targets.cache_clear()
        else:
            if ctx.strip():
                assert 'N_0=11' in ctx and 'J(2), J(3)' in ctx
            M=[int(fullmatch(r'Take the multiplier m=(\d+)\.',p)[1]) for p in a['opening']]
            def deduce(K):
                return ({x*y for x,y in combinations_with_replacement(K,2)}|{x-1 for x in K if x>2})-K
            winners=[[],[]]
            for k,s in options.items():
                a1,b=fullmatch(r'Prove J\((\d+)\) by grouping into (two|three) blocks\.',s).groups()
                x,r=int(a1),{'two':2,'three':3}[b]
                D={2,3,4}
                assert r in D and x%r==0 and x//r in D and x not in D
                def symbolic(K,m,budget):
                    # Current symbolic arity = p*N_k - q; both p and q are nondecreasing.
                    states={(1,0)}
                    for _ in range(budget):
                        states={(u,v)for p,q in states for u,v in ([(p*t,q*t)for t in K]+[(p,q+1)])
                                if m%u==0 and v<=1}
                        if (m,1) in states:return True
                    return False
                def replay(seq):
                    K=set(D)
                    for t in seq:
                        assert t in deduce(K)
                        K.add(t)
                    return K
                base=replay([x,12,11])
                # 11 prime requires 12. These two lines can always be moved immediately after x.
                assert all(11%d for d in range(2,11))
                states={frozenset(base)}
                for fixed in range(3,6):
                    for j,m in enumerate(M):
                        possible=any(symbolic(K,m,7-fixed) for K in states)
                        if possible:
                            assert not any(symbolic(K,m,6-fixed) for K in states)
                            if k not in winners[j]:winners[j].append(k)
                    if fixed<5:states={K|{z} for K in states for z in deduce(K)}
                # In isolation each symbolic step can be obtained in six lines.
                for m,S in [(55,[8,7,56,55]),(90,[6,5,15])]:
                    K=replay(S)
                    assert 11 not in K and symbolic(K,m,6-len(S))
        (u,),(v,)=winners
        assert u!=v
        return u+v
    return check(spec)


def r52_hle(spec):
    """HLE mathematical verifiers, entirely offline and independent of the author's labels."""


    def _pick(cases):
        won=[letter for letter,eligible in cases if eligible]
        if len(won)!=1:
            raise ValueError("No unique action")
        return won[0]


    def _rank(rows):
        from fractions import Fraction
        piv={}
        for row in rows:
            r=list(map(Fraction,row))
            for i in range(len(r)):
                if not r[i]:
                    continue
                if i not in piv:
                    piv[i]=[x/r[i] for x in r]
                    break
                r=[x-r[i]*y for x,y in zip(r,piv[i])]
        return len(piv)


    def _multipliers(a):
        from itertools import combinations
        def formal(indices):
            v=[0]*17
            for j in indices:
                if abs(j)==18:
                    continue
                u=min(abs(j),36-abs(j))
                v[u-1]+=(1 if j>0 else -1)*(1 if abs(j)<18 else -1)
            return v
        data=[(2,1),(2,2),(2,4),(2,5),(2,8),(4,1),(4,4)]
        rows={letter:formal([k+i*36//d for i in range(d)]+[-d*k])
              for letter,(d,k) in zip("abcdefg",data)}
        targets={"common":[1,-8,-14,-16,-17], "X":[1,-2,5,-8,-13,16,-17],
                 "Y":[1,-2,4,-5,-8,10,13,-14,-17]}
        pairs={}
        for name,t in targets.items():
            triples=[]
            for support in combinations(rows,3):
                r=[rows[k]for k in support]
                if _rank(r)==_rank(r+[formal(t)]):
                    triples.append(support)
            assert len(triples)==3 and set().union(*map(set,triples))==set(rows)
            pairs[name]={u for p in triples for u in combinations(p,2)}
        def choose(o):
            works=pairs["common"] & pairs[o[-2]]
            assert len(works)==2
            return _pick((k,any(v[-2] in u for u in works))for k,v in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _compressions(a):
        from itertools import combinations
        moves=dict(zip("abcdefghi",("51","62","73","84","31","42","75","86","83")))
        def works(X,Y,letters):
            todo=[set(X)]
            seen=set()
            while todo:
                A=todo.pop()
                if frozenset(A) in seen:
                    continue
                seen.add(frozenset(A))
                if len(A & set(Y))<2:
                    return True
                for k in letters:
                    x,y=moves[k]
                    if x in A and y not in A:
                        todo.append(A-{x}|{y})
            return False
        def choose(o):
            records=[("2347","3467"),("3458","3456"),("3468",o[-5:-1])]
            legal=[{t for t in combinations(moves,4) if works(x,y,t)} for x,y in records]
            good=set.intersection(*legal)
            assert good
            options={k:t.split(",")[0][-1] for k,t in a["options"].items()}
            for u in options.values():
                assert all(any(u in t for t in family) for family in legal)
                for x,y in records:
                    assert len(set(x)&set(y))==3
                    i,j=moves[u]
                    assert i not in x or j in x
            return _pick((k,any(u in t for t in good)) for k,u in options.items())
        return "".join(map(choose,a["opening"]))


    def _resonance(a):
        from fractions import Fraction as F
        from math import comb
        def moment(f,m=0):
            return sum(F(x,j+m+1)for j,x in enumerate(f))
        def D(f):
            return [moment(f,m) for m in (2,1,0)]
        W=D([6,12])
        W[0]-=F(25,2)
        assert not moment(W) and moment(D([1]))==F(11,12)
        def choose(o):
            r=int(o[-2])
            h=[0]*(r-2)+[140*(-1)**i*comb(4,i)*(r+i)*(r+i-1)for i in range(5)]
            c,y,z=D(h)
            assert not y and not z and moment(D(W))==F(293,120)
            v=[W[0]+c]+W[1:]  # v(t)=t*v
            u0=-F(403,120)
            u2=moment(D(v))   # (1-t)Pu=u0+t^2*u2
            residue=u0+u2
            assert residue in {0,-F(55,108)}
            return _pick((k,bool(residue)==s.startswith("Rule out")) for k,s in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _responses(a):
        from fractions import Fraction as F
        def choose(o):
            J=F(o.split("=")[1].rstrip("."))
            K={F(5,16):F(1,15),F(11,32):F(1,18)}[J]
            g=lambda s:F(1,s)+F(33,64)*s-J*max(s-2,0)
            def passes(e):
                slack=lambda s:F(1,16)+K*abs(e-s)-abs(g(s)-g(e))
                if min(map(slack,[1,2,4]))<0:
                    return False
                for left,right in ((1,2),(2,4)):
                    A=F(33,64)-(J if left==2 else 0)+(K if e<=left else -K)
                    B=g(left)-g(e)+F(1,16)+K*abs(left-e)-F(1,left)-A*left
                    if A*left**2<1<A*right**2 and B<0 and B*B>4*A:
                        assert slack(F(3,2))<0
                        return False
                return True
            states={e:passes(e) for e in (1,2,4)}
            # Piecewise convexity reduces the full threshold to the maximum of these three.
            assert sum(states.values())==2
            return _pick((k,not states[int(v.split("{")[1][0])])for k,v in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _saddleclock(a):
        from math import comb
        from fractions import Fraction as F
        def C(n,k):
            return comb(n,k) if 0<=k<=n else 0
        def seq(op,n):
            if "(−1)" in op:
                return sum((-1)**(n+k)*C(2*n,k)*C(4*n,3*n-k)for k in range(2*n+1))
            if "C(n,k)²" in op:
                return sum(C(n,k)**2*C(2*n,n) for k in range(n+1))
            assert "3n−2k" in op
            return sum(C(2*n,k)*C(2*n,3*n-2*k)for k in range(2*n+1))
        def choose(o):
            sign=-1 if "a=−1" in o else 1
            def mul(x,y):
                out=[0]*(len(x)+len(y)-1)
                for i,u in enumerate(x):
                    for j,v in enumerate(y):
                        out[i+j]+=u*v
                return out
            p=[F(1,2),F(1,2)]
            Z=[-F(1,2),F(1,2)]
            q=mul([1,1],[(1+sign)*u+(3-sign)*v for u,v in zip(mul(p,p),mul(Z,Z))])
            fac=mul([1,1],([1,-2,1] if sign==-1 else [1,0,1]))
            assert q==fac
            # Formal proof by factorization above and binomial expansion. Distinguish wrong series at n=2.
            w=[1]
            c=[]
            for n in range(6):
                c.append(w[3*n])
                w=mul(mul(w,q),q)
            assert all(seq(op,1)==4 for op in a["options"].values())
            assert len({seq(op,2) for op in a["options"].values()})==3
            return _pick((k,[seq(op,n)for n in range(len(c))]==c)for k,op in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _nestings(a):
        from itertools import combinations,product
        blocks="0246 1357 0145 2367 0347 1256 0123 4567 0257 1346 0167 2345 0356 1247".split()
        assert all(sum(set(t)<=set(b)for b in blocks)==1 for t in combinations("01234567",3))
        def splits(b):
            w,x,y,z=b
            return [{w+x,y+z},{w+y,x+z},{w+z,x+y}]
        def covers(i,used,path):
            if i==len(blocks):
                assert len(used)==28
                yield path
                return
            for s in splits(blocks[i]):
                if not s & used:
                    yield from covers(i+1,used|s,path+[s])
        rows=list(covers(0,set(),[]))
        records=[]
        for r,b in product(rows,rows):
            if "02" in r[0] and "01" in r[2] and all(x!=y for x,y in zip(r,b)):
                rem,=[t for t in splits("2345") if t not in (r[11],b[11])]
                records.append((b[9],rem))
        assert len(rows)==24 and len(records)==4
        assert all(any(t==r for _,r in records) for t in splits("2345"))
        def choose(o):
            blank=[r for b,r in records if o[-3:-1] in b]
            return _pick((k,any(op.split()[2] in r for r in blank))for k,op in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _fanloops(a):
        def move(j,c):
            return c[(c.index(j)+1)%len(c)] if j in c else j
        def choose(o):
            m=o.split("(")[1].split(")")[0]
            graph={str(i)+s:set()for i in range(1,7)for s in "LH"}
            for word in (["123456"],["15",m,"13526"],["16352",m,"1623"]):
                p={}
                for j in "123456":
                    v=j
                    for c in word:
                        v=move(v,c)
                    graph[j+"L"].add(v+"H")
                    graph[v+"H"].add(j+"L")
                    p[j]=v
                cur="1"
                for _ in range(5):
                    cur=p[cur]
                    assert cur!="1"
                assert p[cur]=="1"
            todo=["1L"]
            seen=set()
            while todo:
                i=todo.pop()
                seen.add(i)
                todo.extend(graph[i]-seen)
            x="".join(sorted(v[0]for v in seen if v[1]=="L"))
            y="".join(i for i in "123456" if i not in x)
            assert len(x)==3
            todo=[y[0]+"L"]
            while todo:
                i=todo.pop()
                seen.add(i)
                todo.extend(graph[i]-seen)
            assert len(seen)==12
            return _pick((k,x in v and y in v) for k,v in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _splitmass(a):
        from fractions import Fraction as F
        from itertools import product
        tree=[(7,9),(7,4),(7,10),(7,2),(9,1),(9,6),(4,11),(4,12),(4,3),(10,8),(10,13),(2,5)]
        root={7:[0]*12}
        for i,(x,y) in enumerate(tree):
            v=root[x].copy()
            v[i]=1
            root[y]=v
        def dot(x,y):
            return sum(a*b for a,b in zip(x,y))
        def choose(o):
            last=tuple(map(int,o.split("{")[1].split("}")[0].split(",")))
            pairs=[(1,11),(12,8),last]
            P=[[x-y for x,y in zip(root[i],root[j])]for i,j in pairs]
            G=[[dot(r,t) for t in P]for r in P]
            assert all(abs(x)==(4 if i==j else 1)for i,row in enumerate(G)for j,x in enumerate(row))
            # Each Gram matrix is sign-conjugate to 5I-J or 3I+J, J the all-ones matrix.
            pos=G[0][1]*G[1][2]*G[2][0]
            assert any(all(G[i][j]*s[i]*s[j]==pos for i in range(3) for j in range(i))for s in product([-1,1],repeat=3))
            penalty=F(3,16)
            valid=penalty*(5 if pos<0 else 6)<=1
            assert 5*penalty<1
            def slack(h):
                return sum((h[i]-h[j])**2 for i,j in tree)-penalty*sum((h[i]-h[j])**2 for i,j in pairs)
            test=[]
            for s in product([-1,1],repeat=3):
                w=[dot(t,s)for t in zip(*P)]
                h={i:dot(r,w)for i,r in root.items()}
                lo,hi=min(h.values()),max(h.values())
                test.append(slack({i:F(v-lo,hi-lo)for i,v in h.items()}))
            assert (min(test)>=0)==valid
            return _pick((k,v.startswith("Verify")==valid) for k,v in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _squarering(a):
        from itertools import product
        from math import isqrt
        def codes(n):
            return [complex(i,j)for i in range(1,isqrt(n)+1)for j in range(1,isqrt(n)+1) if i*i+j*j==n]
        sides=[codes(n)for n in (65,250,170,325)]
        assert list(map(len,sides))==[4,4,4,6]
        def choose(o):
            x0=complex(*map(int,o.split("(")[1].split(")")[0].split(",")))
            viable=set()
            fits=set()
            closes=set()
            for seq in product(*sides):
                es=[z*1j**i for i,z in enumerate(seq)]
                x=x0
                corners=[]
                for e in es:
                    corners.extend((x,x+e,x-e*1j,x+e-e*1j))
                    x+=e
                if x==x0:
                    closes.add(seq[0])
                    assert all((e.conjugate()*f).imag>0 for e,f in zip(es,es[1:]+es[:1]))
                if all(0<=v.real<=48 and 0<=v.imag<=48 for v in corners):
                    fits.add(seq[0])
                    if x==x0:
                        viable.add(seq[0])
            opts={k:complex(*map(int,v.split("(")[1].split(")")[0].split(",")))for k,v in a["options"].items()}
            assert len(viable)==1 and set(opts.values())<=fits & closes
            return _pick((k,x in viable)for k,x in opts.items())
        return "".join(map(choose,a["opening"]))


    def _firstreturn(a):
        from fractions import Fraction as F
        import re
        rows=re.findall(r"(?m)^[A-L]\s+([+-]{7})\s+(\d+)$","\n".join(a["history"]))
        assert len(rows)==12
        yes=set()
        for i,(s,n) in enumerate(rows):
            diff=den=F(1)
            for sign in s:
                diff*=2 if sign=="+" else F(1,2)
                den+=diff
            assert 8*den==int(n)
            if den<=9:
                yes.add(i)
        def cells(T,j):
            P={i for i in T if rows[i][0][j-1]=="+"}
            return P,T-P
        def close(T,pool,k):
            if not T-yes or not T&yes:
                return True
            return k>0 and any(all(close(t,pool-{j},k-1)for t in cells(T,j))for j in pool)
        def choose(o):
            allowed=set(range(1,8))-{int(o.split("lead ")[1][0])}
            def works(j):
                assert j in allowed
                ts=cells(set(range(12)),j)
                assert all(len(t)==6 and len(t&yes)==3 for t in ts)
                nxt=allowed-{j}
                menus=[{x for x in nxt if all(close(z,nxt-{x},1)for z in cells(t,x))}for t in ts]
                assert any(menus) and not set.intersection(*menus)
                return all(menus)
            return _pick((k,works(int(s[-2])))for k,s in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def check(a):
        return {"multipliers":_multipliers,"compressions":_compressions,"resonance":_resonance,
                "responses":_responses,"saddleclock":_saddleclock,"nestings":_nestings,
                "fanloops":_fanloops,"splitmass":_splitmass,"squarering":_squarering,
                "firstreturn":_firstreturn}[a["name"]](a)
    return check(spec)


def r52_hleb(spec):
    """Second HLE group. Compute decisions from the mathematical constraints only."""


    def _pick(cases):
        won=[letter for letter,eligible in cases if eligible]
        if len(won)!=1:
            raise ValueError("No unique action")
        return won[0]


    def _gridorbits(a):
        import re
        def move(K,d):
            u,v=d
            return frozenset(((x+u)%60,(y+v)%60,z)for x,y,z in K)
        def reps(D):
            return min(tuple(sorted(move(D,(-x,-y))))for x,y,z in D if z=="O")
        def choose(o):
            block=[1,5,9,int(o[-3:-1])]
            y=0
            K=set()
            for i in range(20):
                K.add((3*i,3*y,"O"))
                y=(y+block[i%4])%20
                K.add((3*i,3*y,"X"))
            assert y==0 and len({v for _,v,z in K if z=="O"})==20
            def diagram(u,v):
                blocks=[move(K,p) for p in [(0,0),u,v]]
                D=frozenset.union(*blocks)
                assert all(len({p[i] for p in D if p[2]==s})==60 for s in "OX" for i in (0,1))
                return D,sorted(reps(blocks[i]|blocks[i-1]) for i in range(3))
            ref,pairs=diagram((16,28),(32,44))
            matches=set()
            for _ in range(4):
                matches.add(reps(ref))
                ref={(-y%60,x,z) for x,y,z in ref}
            assert len(matches)==4
            def valid(s):
                x,y,u,v=map(int,re.findall(r"\d+",s))
                D,P=diagram((x,y),(u,v))
                assert P==pairs
                return reps(D) in matches
            return _pick((k,valid(t))for k,t in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _crimps(a):
        from functools import lru_cache
        from itertools import combinations
        @lru_cache(None)
        def reduce(gaps,marks):
            if len(gaps)==2:
                assert gaps==(60,60)
                return int(gaps[0]==gaps[1]>0 and marks in ("MM","??"))
            count=0
            for i in range(len(gaps)):
                g=gaps[i:]+gaps[:i]
                m=marks[i:]+marks[:i]
                if g[0]<=min(g[-1],g[1]) and (m[0]!=m[1] or m[0]=="?"):
                    nxt=g[2:-1]+(g[-1]-g[0]+g[1],)
                    count+=reduce(nxt,m[2:])
            return count
        A=(35,35,55,40,40,25,25,20,25,60)
        B=(40,20,25,50,30,30,30,40,55,40)
        assert (reduce(A,"?"*10),reduce(B,"?"*10))==(48,36)
        words={"".join("M" if i in t else "V"for i in range(10))for t in combinations(range(10),6)}
        first={w for w in words if reduce(A,w)}
        second={w for w in words if reduce(B,"".join(w[int(j)] for j in "0425968173"))}
        def choose(o):
            tests=[]
            for k,v in a["options"].items():
                prefix=v.split()[1].replace(",","")
                choices={w for w in words if w.startswith(prefix)and (w[3]==w[6])==("equal" in o)}
                assert choices & first and choices & second
                tests.append((k,bool(choices&first&second)))
            return _pick(tests)
        return "".join(map(choose,a["opening"]))


    def _stopdeficit(a):
        from fractions import Fraction as F
        from math import comb
        import re
        m=F(32,5)
        def choose(o):
            k=int(o[-2])
            # Count position sets by the position of the k-th one, independently of the gap argument.
            f=[sum(F((16-t)*comb(t-1,k-1)*comb(16-t,s-k),comb(16,s))
                   for t in range(k,17))if s>=k else 0 for s in range(17)]
            oks=[]
            bounds={}
            for key,op in a["options"].items():
                p,q,r=map(int,re.findall(r"\d+",op))
                cyc=[(p,q,r),(q,r,p),(r,p,q)]
                w={x:(F(192,5)+m-(y+z)*m+y*z)/((x-y)*(x-z)) for x,y,z in cyc}
                assert min(w.values())>0 and sum(w.values())==1
                assert sum(x*w[x]for x in w)==m and sum(x*(x-1)*w[x]for x in w)==F(192,5)
                def Q(t):
                    return sum(F(f[x]*(t-y)*(t-z),(x-y)*(x-z))for x,y,z in cyc)
                assert all(Q(t)>=f[t]for t in (0,16))
                oks.append((key,all(Q(t)>=f[t]for t in range(17))))
                bounds[key]=sum(w[t]*f[t]for t in w)
            winner=_pick(oks)
            assert all(bounds[winner]>b for j,b in bounds.items() if j!=winner)
            return winner
        return "".join(map(choose,a["opening"]))


    def _indexproof(a):
        import re
        s=[0,1,1]
        dep={}
        records=[]
        for i in range(3,51):
            x=i-s[i-1]-1
            y=i-s[i-2]-1
            assert min(x,y)>0
            s.append(s[x]+s[y])
            dep[i]={j for j in (x,y) if j>4}
            if i>4 and i in [int(r.split("|")[0]) for r in a["history"][1].splitlines()]:
                records.append([i,x,y,s[i]])
        assert records==[list(map(int,re.findall(r"\d+",r))) for r in a["history"][1].splitlines()]
        def choose(o):
            goals=set(map(int,re.findall(r"\d+",o)))
            V=set(goals)
            while any(dep[i]-V for i in V):
                V|=set.union(*(dep[i]for i in V))
            assert len(V)==13 and V<={r[0] for r in records}
            def possible(first):
                assert not dep[first] and first in V
                states={frozenset([first])}
                for step in range(2,len(V)+1):
                    new=set()
                    for S in states:
                        for i in V-S:
                            if dep[i]-S:
                                continue
                            done=S|{i}
                            needed=goals.union(*(dep[t]for t in V-done))
                            if len(done&needed)<=3:
                                new.add(done)
                    states=new
                    if step<=6:
                        assert states
                return bool(states)
            return _pick((k,possible(int(v[-2])))for k,v in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _waxbars(a):
        from itertools import product
        import re
        def possible(r):
            # Enumerate actual horizontal placements independently of the monotone-height argument.
            all_counts=set()
            final=[]
            for starts in product(*(range(max(1,5-k),min(4,9-k)+1)for k in r)):
                red=[set(range(j,j+k)) for j,k in zip(starts,r)]
                cols=[[i for i in range(7) if j not in red[i]]for j in range(1,9)]
                if sorted(map(len,cols))!=list(range(8)) or cols[3]:
                    continue
                if any(t and t[-1]-t[0]+1!=len(t)for t in cols):
                    continue
                n=sum(i+2 in t for i,t in enumerate(red))
                all_counts.add(n)
                if sum(i+1 in t for i,t in enumerate(red))==4 and sum(8-i in t for i,t in enumerate(red))==3:
                    final.append(n)
            assert final and {4,5}<=all_counts
            return final
        data={k:possible(list(map(int,re.findall(r"\d",v)))) for k,v in a["options"].items()}
        assert sorted(map(len,data.values()))==[4,5,7]
        def choose(o):
            n=4 if "four" in o else 5
            return _pick((k,n in counts) for k,counts in data.items())
        return "".join(map(choose,a["opening"]))


    def _poleframes(a):
        import re
        # A product acts on angles, measured in twelfths of a turn, by x -> s*x+r.
        def product(word):
            r,s=0,1
            for t in word:
                r=(r+s*int(t[1:]))%12
                if t[0]=="F":
                    s=-s
            assert s==1
            return r
        def choose(o):
            j=int(re.search(r"j=(\d+)",o).group(1))
            old=[product(["F1","R"+str(j),"F3","R5"]),product(["R4","F2","R5","F3"])]
            def works(t):
                word=re.findall("[RF][0-9]",t.translate(str.maketrans("₀₁₂₃₄₅₆₇₈₉","0123456789")))
                assert len(word)==8
                new=[product(word[:4]),product(word[4:])]
                assert all(v in (u,-u%12) for u,v in zip(old,new))
                return any(all((s*u-v)%12==0 for u,v in zip(old,new)) for s in [-1,1])
            return _pick((k,works(v))for k,v in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _pixelproof(a):
        import re
        from itertools import combinations
        def label(i,j):
            return "ABCDE"[i]+str(j+1)
        sites={label(i,j):{label(p,q)for p,q in ((i,j),(i+1,j),(i,j+1),(i-1,j),(i,j-1))
                           if 0<=p<5 and 0<=q<5}for i in range(5)for j in range(5)}
        def step(X):
            return {j for j,S in sites.items()if len(X&S)>=3}
        inputs=re.findall("[A-E][1-5]",a["history"][0])
        assert len(inputs)==len(set(inputs))==13
        # Every proof using fewer inputs can be padded to eight for this monotone rule.
        branches={k:[] for k in a["options"]}
        for T in combinations(inputs,8):
            t1=step(set(T))
            t3=step(step(t1))
            for k,v in a["options"].items():
                if set(re.findall("[A-E][1-5]",v))<=t3:
                    branches[k].append(t1)
        assert sorted(map(len,branches.values()))==[3,11]
        assert all(sum("C5" in X for X in arr)==1 for arr in branches.values())
        def choose(o):
            goals=set(re.findall("[A-E][1-5]",o))
            assert len(goals)==2 and all(not goals<=x for arr in branches.values()for x in arr)
            return _pick((k,goals<=set.union(*arr))for k,arr in branches.items())
        return "".join(map(choose,a["opening"]))


    def check(a):
        return {"gridorbits":_gridorbits,"crimps":_crimps,"stopdeficit":_stopdeficit,
                "indexproof":_indexproof,"waxbars":_waxbars,"poleframes":_poleframes,
                "pixelproof":_pixelproof}[a["name"]](a)
    return check(spec)


def r52_hlec(spec):
    """Small mathematical certificates for the third HLE group. No corpus access."""


    def _pick(cases):
        won=[letter for letter,eligible in cases if eligible]
        if len(won)!=1:
            raise ValueError("No unique action")
        return won[0]


    def _logtails(a):
        from fractions import Fraction as F
        import re
        # Exponents of s, log(1/s), log log(1/s), log log log(1/s) near 0.
        # At the first unequal exponent after s^-1 the log factor must have power below -1.
        def finite(v):
            if v[0]!=-1:
                return v[0]>-1
            return next((x for x in v[1:] if x!=-1),-1)<-1
        def add(*terms):
            return tuple(sum(x) for x in zip(*terms))
        def choose(o):
            p=int(re.search(r"a=(\d+)",o).group(1))
            weight=(1,3,p,0)
            kernel=(0,1,0,0)  # integrated twice, log(b/s)-1+s/b comparable to log(1/s)
            prop=(-1,-2,-1,-1)
            inv=tuple(-x for x in weight)
            assert finite(inv) and not finite((-1,-1,-F(p,2),0))
            upper=finite(add(kernel,kernel,inv))
            witness=finite(add(weight,prop,prop)) and not finite(add(kernel,prop))
            assert upper!=witness
            return _pick((k,upper if "uniform" in v else witness)for k,v in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _signrows(a):
        import re
        from itertools import product,combinations
        from fractions import Fraction as F
        def test(d):
            # Twenty times the prescribed moment matrix before any coordinate changes.
            M=[[20 if i==j else 20-d[tuple(sorted((i,j)))]for j in range(1,6)]for i in range(1,6)]
            A=[list(map(F,r))for r in M]
            while A:
                assert A[0][0]>0
                A=[[A[i][j]-A[i][0]*A[0][j]/A[0][0]for j in range(1,len(A))]for i in range(1,len(A))]
            for S in combinations(range(5),4):
                lo,hi=-20,20
                for v in product((-1,1),repeat=3):
                    z=dict(zip(S,(1,)+v))
                    n=20+sum(M[i][j]*z[i]*z[j]for i,j in combinations(S,2))
                    if v[0]*v[1]*v[2]>0:
                        lo=max(lo,-n)
                    else:
                        hi=min(hi,n)
                assert lo<=hi
            r=[M[i][4]*(1 if i<2 else -1)for i in range(4)]
            if abs(sum(r))>4:
                # Every even T satisfies 2|T|<=T^2. Here E[T^2]=2/5.
                return False
            data=[]
            for x,y in product((1,-1),repeat=2):
                h=(1,x,y,x*y)
                m=4 if sum(h)==4 else 52
                u=sum(v*w for v,w in zip(h,r))
                for z in [-1,1]:
                    data.append(((1,x,-y,-x*y,z),m//2+z*u))
            assert min(t for _,t in data)>=0 and sum(t for _,t in data)==160
            return all(sum(t for w,t in data if w[i-1]!=w[j-1])==4*n for (i,j),n in d.items())
        def choose(o):
            d={(1,2):26,(3,4):26,(1,3):14,(1,4):14,(2,3):14,(2,4):14,(1,5):int(o[-3:-1])}
            return _pick((k,test({**d,**dict(zip(((2,5),(3,5),(4,5)),map(int,re.findall(r"\d+",t))))}))
                         for k,t in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _gapcurves(a):
        from collections import Counter
        import re
        def histogram(X):
            assert len(set(X))==len(X)==12
            D=Counter(x-y for x in X for y in X)
            assert {k for k in D if k>0}==set(range(1,21))|{22,24,26}
            assert sum(k*k*n for k,n in D.items())==16678
            return D
        choices={k:histogram(list(map(int,re.findall(r"\d+",v))))for k,v in a["options"].items()}
        assert sorted(d[1]for d in choices.values())==[3,4,5]
        def choose(o):
            m=int(re.search(r"m=(\d+)",o).group(1))
            d=histogram([0,2,6,7,9,13,20,22,26,m,m+2,m+6])
            assert d==histogram([30+6-i+j for i in [0,2,6]for j in [0,7,m,20]])
            return _pick((k,x==d)for k,x in choices.items())
        return "".join(map(choose,a["opening"]))


    def _ringlayers(a):
        from fractions import Fraction as F
        from itertools import product
        import re
        for i in range(9):
            h=1+F(4*i,5)
            assert 1<=h<=F(42,5)-1
        # 144 sin²(pi/24) = 72-18*(sqrt(6)+sqrt(2)).
        assert F(6)>F(2449,1000)**2 and F(2)>F(1414,1000)**2
        assert 72-18*F(3863,1000)<3 and 72-18*F(3865,1000)>2
        assert F(6)<F(2450,1000)**2 and F(2)<F(1415,1000)**2
        assert 72-36*F(7,4)>4 and F(8,5)**2+2>4 and F(4,5)**2+3<4 and F(12,5)>2
        P=(0,4,13)
        def near(d,span):
            return all(min((d+x-y)%24,(y-x-d)%24)>=(2 if span==1 else 1) for x in P for y in P)
        moves=[d for d in range(24) if near(d,1)]
        assert moves==[2,6,7,17,18,22]
        join={(p,q) for p in moves for q in moves if near(p+q,2)}
        ends=[set() for _ in range(24)]
        for path in product(moves,repeat=4):
            if all(z in join for z in zip(path,path[1:])):
                ends[sum(path)%24].add(path[-1])
        def choose(o):
            top=int(o[-3:-1])
            def valid(t):
                p=int(re.search(r"phase (\d+)",t).group(1))
                left,right=ends[p],ends[(top-p)%24]  # reversibility of increment order
                assert len(left)==len(right)==2
                return any((i,j)in join for i in left for j in right)
            return _pick((k,valid(v))for k,v in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def check(a):
        return {"logtails":_logtails,"signrows":_signrows,"gapcurves":_gapcurves,
                "ringlayers":_ringlayers}[a["name"]](a)
    return check(spec)


def r52_hled(spec):
    """Late HLE group. Recompute decisions directly from the mathematical constraints."""


    def _pick(cases):
        won=[letter for letter,eligible in cases if eligible]
        if len(won)!=1:
            raise ValueError("No unique action")
        return won[0]


    def _sampledroots(a):
        from itertools import product
        from math import prod
        def choose(o):
            s=int(o[-2])
            # At least one root per residue by the signs at infinity. The fifth is integral
            # by Vieta, so the bound on squared sum confines every root to [-6,6].
            reps=[[x for x in range(-6,7) if x%4==j]for j in range(4)]
            possible=set()
            near=set()
            for u in product(*reps):
                t=u+(s-sum(u),)
                if sum(x*x for x in t)>38:
                    continue
                P=lambda n:prod(n-r for r in t)
                bad=[n for n in range(min(t)-4,max(t)+1) if P(n)*P(n+4)<0]
                if not any(-5<=n<=2 for n in bad):
                    near.add(bool(P(0)))
                if not bad:
                    possible.add(bool(P(0)))
            assert near=={True,False} and False in possible
            return _pick((k,t.startswith("Admit")==(True in possible))for k,t in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _trailcodes(a):
        from collections import Counter
        from itertools import combinations
        words=["".join(t.split()[1:])for t in a["history"][0].splitlines()if t.startswith(("Old ","New "))]
        def path(w):
            adj={x:set()for x in w}
            for x in w:
                assert w.count(x)==2
                inside=w[w.index(x)+1:w.rindex(x)]
                adj[x]={y for y in w if inside.count(y)==1}
            assert sorted(map(len,adj.values()))==[1,1]+[2]*9
            p=[next(x for x in w if len(adj[x])==1)]
            while len(p)<11:
                y,=adj[p[-1]]-set(p)
                p.append(y)
            return p
        def table(w,p):
            pair=[(w.index(x),w.rindex(x))for x in p]
            counts={}
            for n in range(12):
                for S in combinations(range(11),n):
                    succ=list(range(1,len(w)))+[0]
                    for j in S:
                        x,y=pair[j]
                        succ[x],succ[y]=succ[y],succ[x]
                    seen=set()
                    circuits=0
                    for y in range(len(w)):
                        if y in seen:
                            continue
                        circuits+=1
                        while y not in seen:
                            seen.add(y)
                            y=succ[y]
                    counts[S]=circuits-1
            return counts
        old,new=map(path,words)
        t=table(words[0],old)
        assert t==table(words[1],new)
        assert all(t[S]==v for k,v in t.items()for S in [tuple(10-i for i in reversed(k))])
        def distance(i):
            assert Counter(v for S,v in t.items()if i in S and len(S)==2)=={0:2,2:8}
            assert Counter(v for S,v in t.items()if i in S and len(S)==4)=={0:14,2:82,4:24}
            return min(i,10-i)
        def choose(o):
            d=distance(old.index(o[-2]))
            return _pick((k,distance(new.index(v[-2]))==d)for k,v in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _squareplates(a):
        from fractions import Fraction as F
        from itertools import combinations
        import re
        def dot(x,y):
            return x[0]*y[0]+x[1]*y[1]
        def plus(x,y,s=1):
            return x[0]+s*y[0],x[1]+s*y[1]
        def J(x):
            return -x[1],x[0]
        def centers(A,B):
            h=plus(A[0],A[1])
            D=J(plus(h,plus(B[0],B[1]),-1))
            assert dot(D,D)>0
            t=F(dot(D,h),dot(D,D))
            return {(0,0),(t*D[0],t*D[1])}
        def fits(A,X,strict=True):
            p,q,r=A
            assert dot(p,q)==0
            U=plus(X,q,-1)
            if not dot(U,U):
                U=J(plus(X,p,-1))
            if dot(U,r)<0:
                U=tuple(-t for t in U)
            V=J(U)
            h=dot(U,r)
            if h<=0:
                return False
            for c,z,n,t in ((p,r,U,V),(q,J(r),V,U)):
                for s in [-1,1]:
                    y=plus(plus(c,z,s),X,-1)
                    if dot(y,n)!=s*h or (strict and abs(dot(y,t))>=h):
                        return False
            return True
        def choose(o):
            a1=((-1,-3),(9,-3),(1,30))
            a2=((0,8),(int(re.search(r"k=(\d+)",o).group(1)),0),(48,18))
            def ok(op):
                x,y,z,w=map(int,re.findall(r"-?\d+",op.replace("−","-")))
                plates=(a1,a2,((x,y),(z,w),(48,18)))
                assert all(fits(A,(0,0),False)for A in plates)
                for A,B in combinations(plates,2):
                    assert any(fits(A,X) and fits(B,X)for X in centers(A,B))
                return any(all(fits(A,X) for A in plates)for X in centers(a1,a2))
            return _pick((k,ok(v))for k,v in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _widthcheck(a):
        from fractions import Fraction as F
        import re
        # Square F(t) at x=t². Isolate both roots of the stationary quadratic rationally.
        C=lambda x:x*(1-x)**2*(1-3*x)**4
        Q=lambda x:1-18*x+21*x*x
        lo,hi=F(797,1000),F(798,1000)
        assert Q(0)>0>Q(F(1,16)) and Q(lo)<0<Q(hi)
        assert hi<F(894,1000)**2
        cap=max(F(1,16),hi*(1-lo)**2*(3*hi-1)**4)
        def choose(o):
            k=F(re.search(r"a=(\d+/\d+)",o).group(1))
            assert 128-3*k-F(25+2*32**2+2*5*224,64)>0
            assert all(C(F(j,20)**2)<k*k for j in range(1,21))
            passes=cap<k*k
            fails=C(F(4,5))>k*k
            assert passes!=fails
            return _pick((j,passes if v.startswith("Certify") else fails)for j,v in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def check(a):
        return {"sampledroots":_sampledroots,"trailcodes":_trailcodes,"squareplates":_squareplates,
                "widthcheck":_widthcheck}[a['name']](a)
    return check(spec)


def r52_hlee(spec):
    """Finite checks for proof continuations, using the visible problem, history, options and premise."""


    def check(a):
        from fractions import Fraction as F
        from itertools import product,combinations
        import re

        text=" ".join(" ".join(a["history"]).split())
        opts=a["options"]

        def sole(flags):
            result,=[key for key,valid in flags.items()if valid]
            return result

        def strip():
            # Walk the actual connector graph. No advance assumption about how
            # often a walk may change rows in the same direction.
            assert "self-avoiding" in a["problem"] and "five-edge" in text
            assert "2L_n+5" in text and "i↦5−i" in text and "undirected" in text
            M=int(re.search(r"rows 0 through (\d+)",text,re.I)[1])
            j,k=map(int,re.search(r"d,(\d+),(\d+) respectively",text).groups())
            def pair(s):return tuple(map(int,s))
            core=[pair(v)for v in re.search(r"(\d\d), (\d\d), (\d\d) and",text).groups()]
            additions={key:pair(re.search(r"Add (\d\d)",t)[1])for key,t in opts.items()}
            def copies(pairs):
                return set(pairs)|{(M-x,M-y)for x,y in pairs}
            def choose(d):
                rows=range(M+1)
                adj={(i,r):set()for i in range(4)for r in rows}
                for i,w in enumerate((d,j,k)):
                    for r,s in product(rows,repeat=2):
                        if abs(r-s)==w:
                            adj[i,r].add((i+1,s))
                            adj[i+1,s].add((i,r))
                def extend(w):
                    if len(w)==6:
                        if w[-1][0]==3:yield w[0][1],w[-1][1]
                        return
                    for v in adj[w[-1]]:
                        if v in w or (len(w)<5 and v[0]not in (1,2)):continue
                        yield from extend(w+[v])
                links={p for x in rows for p in extend([(0,x)])}
                def join(S):
                    return {(i,b)for i,x in S for y,b in S if (x,y)in links}
                # Even the competing promises hold at every level under a
                # joint induction. Test which statement can be reused on its own.
                whole=copies([*core,*additions.values()])
                assert whole<=join(whole)
                flags={}
                for key,p in additions.items():
                    S=copies([*core,p])
                    res=join(S)
                    assert core[0]in res and p in res and len(S)==8
                    flags[key]=S<=res
                    if not flags[key]:assert len(S-res)==2
                return sole(flags)
            assert len({choose(i)for i in (1,2,3)})==3
            return "".join(choose(int(re.search(r"d=(\d+)",s)[1]))for s in a["opening"])

        def triple():
            # Form the Jacobian of all three right sides. Solve each candidate
            # pair's linearized equations before testing the derivative on return.
            assert "x=A+p T(y)+T(z)" in text and "y=B+T(x)" in text
            assert "z=C+q T(x)−r T(y)" in text and "T′(0)=1" in text
            q,r=map(F,re.search(r"q=([\d/]+) and r=([\d/]+)",text).groups())
            def choose(p,q):
                flags={}
                for key,words in opts.items():
                    i,j,k=["xyz".index(v)for v in re.search(r"for (.) and (.) with (.) free",words).groups()]
                    assert sorted([i,j,k])==[0,1,2]
                    # After solving, each column contains a single derivative
                    # variable. All determinant numerators are multi-affine in
                    # those three slopes. Positive denominators allow the same
                    # corner test on denominator ± numerator.
                    bounds=[]
                    for u,v,w in product((F(0),F(1)),repeat=3):
                        J=((0,p*v,w),(u,0,0),(q*u,-r*v,0))
                        det=1-J[i][j]*J[j][i]
                        assert 0<det<2
                        di=J[i][k]+J[i][j]*J[j][k]
                        dj=J[j][k]+J[j][i]*J[i][k]
                        num=J[k][i]*di+J[k][j]*dj
                        bounds.append(abs(num)/det)
                    flags[key]=max(bounds)<1
                    # The final corner occurs for zero translations and parameter.
                    if not flags[key]:assert bounds[-1]>1
                return sole(flags)
            assert len({choose(x,y)for x,y in ((-q,q),(q,q),(q,-q))})==3
            return "".join(choose(F(re.search(r"is ([\d/−]+)",s)[1].replace("−","-")),q)
                           for s in a["opening"])

        def bad():
            # Enumerate all short nonempty gaps that obey the relevant end rule.
            # Empty and length-four-or-longer gaps are accepted at all positions.
            alph=re.search(r"([a-e]{5}) and (?:the lower order is )?([a-e]{5})",text).groups()
            assert "increasing" in text and "decreasing" in text and "at least four" in text
            assert "first" in text and "final" in text and "modulo 5" in text
            ranks=[int(s)for s in re.search(r"\(([\d,]+)\) with s added",text)[1].split(",")]
            assert all(sorted(row)==list("abcde")for row in alph)and sorted(ranks)==list(range(5))
            def choose(s):
                order={x:(t+s)%5 for x,t in zip("abcde",ranks)}
                def allowed(g,alpha,kind):
                    if not g or len(g)>=4:return True
                    if kind=="inside":
                        return any(order[x]<order[y]for x,y in combinations(g,2))
                    if len(g)!=3:return False
                    keys=[alpha.index(x)for x in g]
                    if kind=="final":keys.reverse()
                    return keys[0]<keys[1]<keys[2]
                table={}
                for row,alpha in enumerate(alph):
                    for end in ("first","final"):
                        eligible=["".join(g)for n in (1,2,3)for g in product(alpha,repeat=n)
                                  if allowed(g,alpha,end)]
                        assert len(eligible)==10
                        bad=[g for g in eligible if not allowed(g,alpha,"inside")]
                        # All witnesses have a valid comparison after shortening.
                        # In the failing row every old letter is forced in the
                        # longer word, leaving precisely the bad internal gap.
                        for gap in bad:
                            letter=next(x for x in alpha if x not in gap)
                            a,b=(4,5)if end=="first"else (5,4)
                            x=letter*9
                            y=letter*a+gap+letter*b
                            assert x[:4]==y[:4] and x[-4:]==y[-4:] and y.count(letter)==len(x)
                            trim=slice(4,None)if end=="first"else slice(None,-4)
                            assert y[trim]==(gap+x[trim] if end=="first"else x[trim]+gap)
                            assert allowed(gap,alpha,end)and not allowed(gap,alpha,"inside")
                        table[row,end]=not bad
                flags={}
                for key,words in opts.items():
                    upper,lower=re.findall(r"(first|final) four",words)
                    flags[key]=table[0,upper]and table[1,lower]
                return sole(flags)
            assert len({choose(i)for i in (0,2,3)})==3
            return "".join(choose(int(re.search(r"s=(\d+)",s)[1]))for s in a["opening"])

        if "crossing lemma" in a["problem"]:return strip()
        if "coupled fixed point" in a["problem"]:return triple()
        if "minimal bad sequence" in a["problem"]:return bad()
        raise ValueError("Unrecognized proof problem")
    return check(spec)


def r52_hleg(spec):
    """Reconstruct the two proof games from their visible statements."""
    def check(a):
        from fractions import Fraction as F
        from itertools import product,combinations
        import re
        text=" ".join(" ".join(a["history"]).split())
        opts=a["options"]
        def sole(flags):
            ans,=[k for k,x in flags.items() if x]
            return ans
        def carry():
            assert "base-five" in a["problem"] and "x+v=y+5u" in text and "0,1,2,3" in text
            def read(s):
                return set(map(int,s.replace("−","-").split(",")))
            D=read(re.search(r"D=\{([^}]+)\}",text)[1])
            extra="also permits −5" in text
            if extra:D.add(-5)
            X=set(range(4))
            windows={k:read(re.search(r"W=\{([^}]+)\}",v)[1]) for k,v in opts.items()}
            def proof(W,classes):
                # At a disclosed word the reachable carry set evolves by union.
                E={(x,v):{u for u in W if x+v-5*u in D} for x in X for v in W}
                seen={frozenset({0})}
                while True:
                    more={frozenset(u for v in S for u in E[x,v]) for S in seen for x in X}
                    assert frozenset() not in more
                    if more<=seen:break
                    seen|=more
                if not extra:assert len(seen) in (4,5,7)
                # A causal proof requires a shared continuation before the
                # universal choice of the next remainder. Iterate to closure.
                S={x:W for x in X}
                for m in range(1,len(W)*len(X)+2):
                    nxt={x:{v for v in W if all(any(all(u in S[z] for z in H) for u in E[x,v])
                                                 for H in classes)} for x in X}
                    assert all(nxt[x]<=S[x] for x in X)
                    if any(0 not in t for t in nxt.values()):return -m
                    if S==nxt:return m
                    S=nxt
                raise AssertionError("nondecreasing iteration")
            def winner(groups):
                classes=[set(map(int,p)) for p in groups]
                assert set.union(*classes)==X and sum(map(len,classes))==4
                return sole({k:proof(W,classes)>0 for k,W in windows.items()})
            assert all(proof(W,[X])==-2 for W in windows.values())
            assert len({winner(g) for g in (("01","23"),("02","13"),("03","12"))})==3
            return "".join(winner(re.findall(r"\d\d",line))for line in a["opening"])

        def envelope():
            from functools import lru_cache
            assert "G=2xd+k(d²−2a²/3)" in text and "2a²/3" in text
            assert "three" in text.lower() and "half their sum" in text
            C=F(re.search(r"\((\d+/\d+)\)",a["problem"])[1])
            K={k:F(re.search(r"k=(\d+/\d+)",v)[1]) for k,v in opts.items()}
            A=tuple(map(int,re.search(r"from \{(\d+),(\d+)\}",text).groups()))
            if "negative of either" in text:A=A+tuple(-s for s in A)
            assert "{−1,0,1}" in text
            def score(k,rho,N=3,plan=None,c=C):
                @lru_cache(None)
                def value(i,x,q):
                    if i==N:return x**4-c*q**2
                    def branch(s):
                        rows=[]
                        for d in (-s,0,s):
                            m=F(2*s*s,3)
                            y=2*x*d+k*(d*d-m)
                            w=value(i+1,x+d,q+rho*d*d+(1-rho)*m)
                            rows.append((y,w))
                        # Independently reconstruct the minimizing coefficient by
                        # intersecting affine lines. G averages to zero, so their
                        # upper envelope is coercive unless every slope is zero.
                        assert sum(y for y,w in rows)==0
                        slopes=[(u-v)/(p-r) for (p,u),(r,v) in combinations(rows,2) if p!=r]
                        best=min(max(w-b*y for y,w in rows) for b in slopes+[F(0)])
                        assert all(w<=best for y,w in rows if not y)
                        assert max((w-best)/y for y,w in rows if y>0)<=min(
                               (w-best)/y for y,w in rows if y<0)
                        return best
                    return max(branch(s)for s in (A if plan is None else (plan[i],)))
                return value(0,0,0)
            def choose(label):
                rho=F(1,2) if "averaged" in label else F(1)
                flags={}
                for key,k in K.items():
                    # Negating an amplitude only exchanges the two outside draws.
                    assert all(score(k,rho,n)<0 for n in (1,2))
                    assert all(score(k,rho,plan=w)<0 for w in product(A[:2],repeat=3))
                    flags[key]=score(k,rho)<=0
                return sole(flags)
            assert sum(score(k,F(1,3),c=F(4))<=0 for k in K.values())==1
            return "".join(choose(label) for label in a["opening"])

        if "base-five" in a["problem"]:return carry()
        if "sector" in a["problem"]:return envelope()
        raise ValueError("Unknown lemma")
    return check(spec)


def r52_lean(spec):
    def check(a):
        from itertools import combinations, product, permutations
        from functools import lru_cache
        from fractions import Fraction as F
        from math import gcd
        import re

        def nums(s):
            return tuple(map(int,re.findall(r'-?\d+',s.replace('−','-'))))

        def rank(rows):
            pivots = {}
            for raw in rows:
                row = list(map(F,raw))
                for j in range(len(row)):
                    if row[j] and j in pivots:
                        row = [x-row[j]*y for x,y in zip(row,pivots[j])]
                    elif row[j]:
                        pivots[j] = [x/row[j] for x in row]
                        break
            return len(pivots)

        tag = a['name']
        opts = list(a['options'].items())
        out = ''
        for line in a['opening']:
            if tag=='squaretracks':
                r,=nums(line)
                def orbit(v):
                    def step(row):
                        def tri(x,y,z):return (z,y+2*r*z,x+r*y+r*r*z)
                        return tri(*row[:3])+tri(*row[3:])
                    rows=[v,step(v),step(step(v))]
                    assert rank(rows)==rank(rows+[step(rows[-1])])==3
                    return rows
                Q = [orbit(y) for y in [(0,-1,0,-1,1,-1),(-1,-1,1,0,-2,0)]]
                sizes={k:[rank(orbit(nums(s))+q) for q in Q] for k,s in opts}
                assert all(min(t)<=5 for t in sizes.values()) and max(map(max,sizes.values()))==6
                good=[k for k,t in sizes.items() if max(t)<=5]
            elif tag=='eigenflag':
                h,=nums(line)
                G=(4,6,8,10,11,12,14,15,16,17)
                @lru_cache(None)
                def viable(g,d):
                    if not g:return True
                    return any(viable(rest,d) for p,rest in moves(g,d))
                def moves(g,d):
                    avail=[x for x in g if x-5 not in g and x-d not in g]
                    for p in combinations(avail,2):
                        yield p,tuple(x for x in g if x not in p)
                def second(p,d):
                    g=dict(moves(G,d))[p]
                    return {q for q,t in moves(g,d) if viable(t,d)}
                good=[]
                for k,s in opts:
                    p=nums(s)
                    one,two=second(p,1),second(p,h)
                    assert len(one)==1 and two
                    if one&two:good.append(k)
            elif tag=='colorcases':
                X=(1,1);Y=(3,0);Z=nums(line)
                points=[(4,2),(0,2),(3,1),(1,3),(4,1),(4,3),(0,0),X,Y,Z]
                def right(i,j,k):
                    A,B,C=(points[l] for l in (i,j,k))
                    return sum((x-y)*(z-y)for x,y,z in zip(A,B,C))==0
                tri=[t for t in combinations(range(10),3) if any(right(*p) for p in permutations(t))]
                initial=(-1,)*7+(0,1,2)
                def children(s,i):
                    return [s[:i]+(c,)+s[i+1:] for c in range(3)]
                @lru_cache(None)
                def win(s,r):
                    if any({s[i],s[j],s[k]}=={0,1,2} for i,j,k in tri):return True
                    return r>0 and any(all(win(t,r-1) for t in children(s,i)) for i,c in enumerate(s) if c<0)
                good=[]
                assert not win(initial,2)
                for k,s in opts:
                    idx='abcdefg'.index(s[-2])
                    depths=[next(n for n in range(4) if win(t,n)) for t in children(initial,idx)]
                    assert depths.count(0)==1
                    if max(depths)<=2:good.append(k)
            elif tag=='kernelorder':
                h=line.split(' = ')[-1][0]
                uvw=dict(zip('UVW',[t.split() for t in ('pq qs qr pr ps qr','pq qs ps pr rs qs','qs qs qr rs pq qs')]))
                def edge(t):
                    return tuple((1 if x==t[0] else -1 if x==t[1] else 0) for x in 'pqrs')
                @lru_cache(None)
                def dim(g,subset):
                    return rank([edge(uvw[g][j]) for j in subset])
                good=[]
                for k,s in opts:
                    i='₁₂₃₄₅₆'.index(s[5])
                    assert dim('U',(i,))==1
                    paths=[(i,)]
                    for g in 'VU'+h+'VW':
                        paths=[p+(j,) for p in paths for j in range(6) if j not in p
                               and dim(g,tuple(sorted(p+(j,))))>dim(g,tuple(sorted(p)))]
                        if g=='V' and paths and len(paths[0])==2:assert len(paths)==5
                    if paths:good.append(k)
            elif tag=='fieldcounts':
                h,=nums(line)
                def partitions(n,lo):
                    if n==0:yield ()
                    for j in range(lo,n+1):
                        for rest in partitions(n-j,j):yield (j,)+rest
                def cnt(p,e):return sum(gcd(j,e) for j in p)
                Q=list(partitions(11,2))
                assert len(Q)==14
                good=[]
                for k,s in opts:
                    e,=nums(s)
                    groups=[[p for p in Q if cnt(p,e)==c] for c in {cnt(p,e)for p in Q}]
                    assert len(groups)==5
                    second=[{z for z in [h,28] if len({cnt(p,z) for p in g})==len(g)} for g in groups]
                    assert not set.intersection(*second)
                    if all(second):good.append(k)
            elif tag=='boundarybarrier':
                from math import prod,comb
                b,=nums(line)
                good=[]
                for k,s in opts:
                    roots=[F(x,8) for x in (*nums(s),-8,0,8)]
                    assert prod(2-abs(x)for x in roots)>=3 and b in roots and 0 in roots
                    def bound(j,r):
                        l,t=F(b*j,4),F(b*(j+1),4)
                        return abs(sum(prod((t if z in sub else l)-x for z,x in enumerate(roots))
                                       for sub in combinations(range(6),r))/comb(6,r))
                    if max(bound(j,r)for j in range(4) for r in range(7))<F(9,100):
                        good.append(k)
                    else:
                        assert any(prod(abs(F(i*b,16)-x) for x in roots)>=F(9,100) for i in range(1,16))
            elif tag=='detsteps':
                h,=nums(line)
                X,Y=(1,2,5,7),(h,10,11,12)
                good=[]
                for k,s in opts:
                    strides=nums(s)
                    reach={0}
                    for t in range(1,12):
                        if any(t-j in reach for j in strides):reach.add(t)
                    assert all(any(y-x in reach for y in Y) for x in X)
                    assert all(any(y-x in reach for x in X) for y in Y)
                    if any(all(y-x in reach for x,y in zip(X,Q)) for Q in permutations(Y)):
                        good.append(k)
                    else:
                        def defeats(T):
                            R=[1+any(j-x in reach for x in T) for j in range(1,13)]
                            assert all(u<=v for t in strides for u,v in zip(R,R[t:]))
                            return sum(R[x-1] for x in X)>sum(R[y-1] for y in Y)
                        assert any(defeats(T) for n in range(2,5) for T in combinations(X,n))
            elif tag=='oddwindows':
                h,=nums(line)
                good=[]
                for k,s in opts:
                    parts=nums(s.replace('−r²','−1r²').replace('−','-'))
                    p,q,b,d,e,g=parts
                    c=F(-p,q)
                    def poly(r):return -c*r*r+F(b,d)*r+F(e,g)
                    assert min(poly(F(i,2)) for i in (3,13))>0
                    t,=[F(i,2) for i in range(3,6) if poly(F(i,2)**2)==F(i,2) and F(b,d)-2*c*F(i,2)**2==F(1,i)]
                    assert c>1/(2*t*(1+t)**2)
                    if abs(t*t-h)>F(3,2):good.append(k)
                    else:
                        assert t*t>1 and all(sum(x**(2*n)*(x+poly(-x)**2)for x in (1,-t*t))>=0 for n in [1,2,9])
            elif tag=='relativebasis':
                m,=nums(line)
                A=(0,-1,1,0)
                B=(m,1,m-m*m-1,1-m)
                I=(1,0,0,1)
                def mul(U,V):
                    return tuple(sum(U[2*i+j]*V[2*j+l] for j in range(2)) for i in range(2) for l in range(2))
                def det(t):return t[0]*t[3]-t[1]*t[2]
                def add(u,v,sg=1):return tuple(x+sg*y for x,y in zip(u,v))
                assert mul(A,A)==mul(mul(B,B),B)==(-1,0,0,-1)
                basis=I,A,B,mul(A,B)
                assert rank(basis)==4
                good=[]
                for k,s in opts:
                    S=tuple(sum(x*y for x,y in zip(v,nums(s))) for v in zip(*basis))
                    assert det(S)
                    # P=S(xI+yA) must commute with B. Every nonzero xI+yA is invertible over Q.
                    assert det(A)==1 and A[0]+A[3]==0
                    if rank([add(mul(T,B),mul(B,T),-1) for T in [S,mul(S,A)]])<2:
                        good.append(k)
            elif tag=='reflectionpairs':
                h,=nums(line)
                V=[(0,0,0),(6,1,5),(4,1,6),(1,2,1),(1,5,h)]
                def diff(P,i,j):
                    return tuple((a-b)%7 for a,b in zip(P[i],P[j]))
                good=[]
                assert len({diff(V,i,j)for i,j in product(range(5),repeat=2)})==21
                for label,s in opts:
                    u,v=nums(s)
                    W=[((x+u*z)%7,(y+v*z)%7) for x,y,z in V]
                    assert len(set(W))==5
                    failures=[]
                    for i,j,k,l in product(range(5),repeat=4):
                        old=diff(V,i,j)==diff(V,k,l)
                        new=diff(W,i,j)==diff(W,k,l)
                        if old!=new:
                            assert new and len({i,j,k,l})==4 and 4 in (i,j,k,l)
                            failures.append((i,j,k,l))
                    if not failures:good.append(label)
            elif tag=='integralsquare':
                from math import isqrt
                h,=nums(line)
                good=[]
                for k,s in opts:
                    p,q,r,t=nums(s)
                    assert p*t-q*r==1
                    x,y,z,w=p+2*h*r,q+2*h*t,r,t
                    assert x+w==158+96*h
                    d=isqrt(x+w+2)
                    assert d*d==x+w+2 and d
                    a0,b,c,v=(F(i,d) for i in (x+1,y,z,w+1))
                    assert a0*v-b*c==1
                    assert (a0*a0+b*c,b*(a0+v),c*(a0+v),b*c+v*v)==(x,y,z,w)
                    if all(e.denominator==1 for e in (a0,b,c,v)):good.append(k)
            elif tag=='sharedsums':
                m,=nums(line)
                def solve(words,vals):
                    rows=[[F(c in w)for c in 'abcdef']+[F(y)]for w,y in zip(words,vals)]
                    for j in range(6):
                        z=next(i for i in range(j,6)if rows[i][j])
                        rows[j],rows[z]=rows[z],rows[j]
                        rows[j]=[x/rows[j][j]for x in rows[j]]
                        for i in range(6):
                            if i!=j:rows[i]=[x-rows[i][j]*y for x,y in zip(rows[i],rows[j])]
                    vec=[r[-1]for r in rows]
                    assert all(sum(x for x,t in zip(vec,'abcdef')if t in w)==y for w,y in zip(words,vals))
                    return vec
                def integral(v):return len(set(v))==6 and all(x.denominator==1 for x in v)
                good=[]
                for k,s in opts:
                    words=s.split('order ')[1].rstrip('.').split(', ')
                    vals=[m**j for j in range(1,7)]
                    v=solve(words,vals)
                    assert len(set(v))==6
                    if integral(v):good.append(k)
                    for i in range(6):
                        assert any(integral(solve(words,vals[:i]+[vals[i]+d]+vals[i+1:])) for d in range(1,6))
            else:
                raise KeyError(tag)
            assert len(good)==1
            out += good[0]
        assert len(set(out))==len(out)==2
        return out
    return check(spec)


def r52_leanb(spec):
    def check(a):
        from itertools import combinations, product, permutations
        from functools import lru_cache
        from fractions import Fraction as F
        import re

        def nums(s):
            return tuple(map(int,re.findall(r'-?\d+',s.replace('−','-'))))

        tag = a['name']
        opts = list(a['options'].items())
        out = ''
        for line in a['opening']:
            if tag=='quadraticlift':
                h,=nums(line)
                def add(u,v):
                    return tuple((a+c,b+d) for (a,b),(c,d) in zip(u,v))
                def mul(u,v):
                    def coeff(t):
                        real=imag=0
                        for j in range(t+1):
                            a,b=u[j];c,d=v[t-j]
                            real+=a*c-b*d
                            imag+=a*d+b*c
                        return real,imag
                    return tuple(coeff(t) for t in range(3))
                zero=(0,0)
                one=((1,0),zero,zero)
                good=[]
                for k,s in opts:
                    v,b=nums(s)
                    t=((0,1),(v,0),(5,b))
                    inv=((0,-1),(v,0),(5,b+v*v))
                    assert mul(t,inv)==one
                    p=add(one,mul(t,t))
                    assert p[0]==zero and p[1]!=zero and mul(mul(p,p),p)==(zero,)*3
                    lhs=add(inv,mul(((h,0),zero,zero),mul(t,mul(p,p))))
                    rhs=tuple((x,-y) for x,y in t)
                    assert lhs[:2]==rhs[:2]
                    if lhs==rhs:good.append(k)
            elif tag=='orbitpolys':
                h,=nums(line)
                good=[]
                for k,s in opts:
                    c,=nums(s)
                    radii={}
                    for r in (1,2,h):
                        v,t=r*(c-r*r),c-3*r*r
                        assert v and t
                        radii[r]=abs(v)
                    def dimension(mode,S):
                        orders={}
                        for r,m in zip((1,2,h),mode):
                            d=radii[r] if S else r
                            orders[d]=max(orders.get(d,0),m)
                        return 2*sum(orders.values())
                    modes=list(product((0,1,2),repeat=3))
                    assert all(dimension(m,True)<=dimension(m,False) for m in modes)
                    if all(dimension(m,True)==dimension(m,False) for m in modes):good.append(k)
                    else:assert dimension((2,2,2),True)<12
            elif tag=='jointarcs':
                h,=nums(line)
                def legal(V,i):
                    W=V[i:]+V[:i]
                    P=[0]
                    for z in W:P.append(P[-1]+z)
                    def ok(j,l):
                        trio=(P[j],P[l]-P[j],P[10]-P[l])
                        return max(trio)-min(trio)<=10
                    return {p for p in combinations(range(1,10),2) if ok(*p)}
                good=[]
                for k,s in opts:
                    i,=nums(s)
                    U=legal([6,8,4,5,9,7,7,5,6,4],i)
                    V=legal([10,5,7,8,2,3,4,2,3,h],i)
                    assert min(len(U),len(V))>=2
                    assert all({p[t]for p in U}&{p[t]for p in V}for t in (0,1))
                    if U&V:good.append(k)
            elif tag=='ceviancontact':
                h=F(*nums(line))
                good=[]
                for k,s in opts:
                    ratio=F(*nums(s))
                    u=1/(2+ratio)
                    v=ratio/(1+2*ratio)
                    assert u/(1-u)+v/(1-v)==1
                    assert (v*v-h)/(h-u*u)>0
                    # Set AC²=1, cos(A)=0. Cyclicity also makes the cosine terms cancel at every angle.
                    r=v/u
                    assert (r+v*v)*(1+u*u*r)==(1-u)**2*(1-v)**2*r+(1+r)*(r*u*u+v*v)+2*(1-u)*(1-v)*(1+r)*v
                    assert (u*u*r+v*v)/(1+r)==u*v
                    if u*v==h:good.append(k)
            elif tag=='carryjoins':
                _,h=nums(line)
                edges=((0,7),(1,7),(2,6),(3,6),(4,8),(6,7),(6,8),(7,8),(7,9),(7,11),(8,9),(8,11),
                       (8,15),(9,12),(9,14),(11,13),(11,16))
                ends=(15,h,12,16,27-h)
                def routes(j,t,E):
                    if j==t:
                        yield ()
                    for e in E:
                        if e[0]==j and e[1]<=t:
                            for path in routes(e[1],t,E):yield (e,)+path
                def solve(j,E):
                    if j==5:return not E
                    for path in routes(j,ends[j],E):
                        rest=E.copy()
                        for step in path:rest.remove(step)
                        if solve(j+1,rest):return True
                    return False
                good=[]
                for k,s in opts:
                    x,y,j,z=nums(s)
                    assert y==j
                    E=list(edges)
                    E.remove((x,y));E.remove((y,z));E.append((x,z))
                    assert len(E)==16 and any((x,z) in p for i,t in enumerate(ends) for p in routes(i,t,E))
                    if solve(0,E):good.append(k)
            elif tag=='compactimages':
                t,=nums(line)
                good=[]
                for k,s in opts:
                    p,q,r=nums(s.replace('=x²','=1x²'))
                    val=p*t*t+q*t+r
                    assert val
                    # The sign is fixed on this explicit neighborhood of the initial coordinate.
                    delta=F(1,100)
                    assert abs(2*p*t+q)*delta+abs(p)*delta**2<abs(val)
                    if val>0:good.append(k)
                    else:
                        x=t+delta
                        assert x!=t and (x-1)*(x-3)!=0 and p*x*x+q*x+r<0
            elif tag=='conictransfer':
                h,=nums(line)
                good=[]
                for k,s in opts:
                    u,v,w=nums(s)
                    # F(m,n) = m (vn+w)/(vm+w), obtained from y/z and x/z on the two lines.
                    # After clearing denominators the difference is affine in each variable.
                    def same(m,n):
                        return (w*m+v*h)*(5*n+6)==(w*n+v*h)*(5*m+6)
                    assert all(j>0 for j in (u,v,w)) and same(1,1) and same(2,2)
                    if all(same(i,j) for i,j in product((1,2),repeat=2)):good.append(k)
                    else:assert not same(1,2)
            elif tag=='nestedgaps':
                h,=nums(line)
                goals=set()
                r=1
                for size in (5,4,4,h,4):
                    goals.add((r,size))
                    r=(r+size)%7
                assert len(goals)==5
                @lru_cache(None)
                def size_of(W):
                    for j,l in sorted(W,key=lambda e:(-e[1],e[0])):
                        pred={(j,l-1),((j+1)%7,l-1)}
                        if l>2 and not W&pred:
                            return min(size_of(W|{x})for x in pred)
                    return len(W)
                good=[]
                for k,s in opts:
                    j,l=nums(s)
                    assert l==2 and sum((j-r)%7<=t-l for r,t in goals)==2
                    n=size_of(frozenset(goals|{(j,l)}))
                    assert 11<=n<=12
                    if n<=11:good.append(k)
            elif tag=='sylowlabels':
                h,=nums(line)
                edges=list(combinations(range(4),2))
                def order(word):
                    t=list(range(4))
                    for x in word:
                        i,j=labels[x]
                        t[i],t[j]=t[j],t[i]
                    power=list(range(4))
                    for m in range(1,5):
                        power=[t[i] for i in power]
                        if power==list(range(4)):return m
                    raise ValueError(word)
                V=set()
                all_orders=set()
                for rest in permutations(edges[1:]):
                    labels=dict(zip('abcdef',[edges[0],*rest]))
                    triple=tuple(order(x) for x in ('abcd','acde','adef'))
                    all_orders.add(triple)
                    if sum(order(s)==2 for s in ('abcf','bcd','abe','be','ace','def'))==h:
                        V.add(triple)
                good=[]
                for k,s in opts:
                    triple=nums(s)
                    assert triple in all_orders
                    assert all(any(all(v[i]==triple[i] for i in sub) for v in V) for sub in combinations(range(3),2))
                    if triple in V:good.append(k)
            else:
                raise KeyError(tag)
            assert len(good)==1
            out += good[0]
        assert len(set(out))==len(out)==2
        return out
    return check(spec)


def r52_leanc(spec):
    def check(a):
        from itertools import permutations, combinations
        from functools import lru_cache
        from fractions import Fraction as F
        import re

        def nums(s):
            return tuple(map(int,re.findall(r'-?\d+',s.replace('−','-'))))

        tag=a['name']
        out=''
        opts=list(a['options'].items())
        for line in a['opening']:
            good=[]
            if tag=='jumporder':
                enabled=' is enabled.' in line
                # Every order used in the decision problem comes from a genuine positive solution.
                U=[]
                for x,y,z,e in permutations((1,3,8,71)):
                    if e==71:continue
                    d=3*x*y*z-e
                    assert x*x+y*y+z*z+d*d==3*(1+x*y*z*d) and d>max(x,y,z)
                    def value(t):return t*t-3*x*y*z*t+x*x+y*y+z*z-3
                    assert value(e)==value(d)==0 and e<max(x,y,z)
                    labels=dict(a=x,b=y,c=z,e=e)
                    order=''.join(sorted(labels,key=labels.get,reverse=True))
                    l=order[0]
                    next_root=3*1*3*8-71
                    labels[l]=next_root
                    assert max(labels,key=labels.get)==order[1]
                    U.append((order,value(y)>0 or (enabled and value(x)>0)))
                assert len({t for t,b in U})==18
                def split(W,p):
                    return tuple(tuple(x for x in W if (x[0].index(p[0])<x[0].index(p[1]))==b)
                                 for b in (False,True))
                @lru_cache(None)
                def depth(W):
                    if len({o[:2]for o,b in W})<=1:return 0
                    return 1+min(max(depth(v)for v in sides)for p in combinations('abce',2)
                                 if all(sides:=split(W,p)))
                for k,s in opts:
                    pair=re.findall(r'\b[abc]\b',s)
                    branches=split(U,pair)
                    assert all(len(z)==9 for z in branches)
                    tail=max(depth(tuple(v for v in z if v[1]==b))for z in branches for b in (0,1))
                    assert tail<=3
                    if tail<=2:good.append(k)
            elif tag=='rhombusreadout':
                h,=nums(line)
                U,V=F(h*h),F(36)
                H=1/U+1/V
                # The active branch parametrizes all 0<t<2, with |p-q|<1/2 even at t=2.
                assert 2*abs(V-U)<U+V
                def points(t):
                    z=t/H
                    p,q=z/(2*U)-F(1,4),z/(2*V)-F(1,4)
                    r,s=p+F(1,2),q+F(1,2)
                    assert p*U-q*V==(V-U)/4 and r*U-s*V==(U-V)/4
                    assert (p*p-r*r)*U+(q*q-s*s)*V+(p+r)*U==0
                    assert (abs(p)+abs(q)<F(1,2))==(0<t<2)
                    assert abs(r)+abs(s)>=F(1,2)
                    return h*(p+r),6*(q+s)
                for k,s in opts:
                    a,b=nums(s)
                    def measure(t):
                        x,y=points(t)
                        return (x-a)**2+b*b+a*a+(y-b)**2
                    f0,f1,f2=map(measure,map(F,[0,1,2]))
                    c2=(f2-2*f1+f0)/2
                    assert c2>0
                    center=-(f1-f0-c2)/(2*c2)
                    if 0<center<2:
                        d=min(center,2-center)/2
                        assert measure(center-d)==measure(center+d) and points(center-d)!=points(center+d)
                    else:good.append(k)
            elif tag=='conjugatebound':
                h=1 if line.endswith('= 1.') else 2
                def scale(x,t):return (x if t&1 else 0)^([0,2,3,1][x] if t&2 else 0)
                def pack(row):return sum(v<<(2*i) for i,v in enumerate(row))
                def shift(x):return pack([scale((x>>(2*i))&3,2) for i in range(4)])
                Z={pack((x,y,x^y,x^scale(y,h))) for x in range(4) for y in range(4)}
                assert len(Z)==16 and {shift(a) for a in Z}==Z
                for k,s in opts:
                    v,t=(pack(['01wu'.index(z) for z in row.split(',')])for row in re.findall(r'\(([1wu,]+)\)',s))
                    assert not {v,t,v^t}&Z and t not in {v,shift(v),shift(shift(v))}
                    S=set(Z)
                    for b in (v,t,shift(v),shift(t)):
                        S.update([x^b for x in S])
                    if len(S)==256:good.append(k)
                    else:
                        assert {shift(a)for a in S}==S
                        ell=next(y for y in range(1,256)if all(bin(x&y).count('1')%2==0 for x in S))
                        def signs(a):
                            return tuple(bin(x&ell).count('1')%2 for x in (a,shift(a),shift(shift(a))))
                        assert all(signs(a)==(0,0,0)for a in S)
                        generators=[signs(1<<j)for j in range(8)]
                        assert all(any(x[i]for x in generators)for i in range(3))
                        for j,x in enumerate(generators):
                            assert signs(shift(1<<j))==x[1:]+x[:1]
            elif tag=='inversebrackets':
                from collections import deque
                def parse(w):
                    it=iter(w)
                    def read():
                        x=next(it)
                        if x!='(':return x
                        v=read(),read()
                        assert next(it)==')'
                        return v
                    t=read()
                    assert next(it,None) is None
                    return t
                def step(t,h=None):
                    if type(t)==str:return
                    l,r=t
                    if type(r)==tuple:yield ((l,r[0]),r[1])
                    if type(l)==tuple:yield (l[0],(l[1],r))
                    if r=='e':yield l
                    if t==h or t in (('a','A'),('b','B'),('c','C')):yield 'e'
                    for a0 in step(l,h):yield (a0,r)
                    for b in step(r,h):yield (l,b)
                initial=parse('(X(a(b(c(C(B(AS)))))))')
                def distances(h):
                    # Generate descendants, then run BFS backwards. A contraction has no forward inverse.
                    parents={initial:[]}
                    stack=[initial]
                    while stack:
                        x=stack.pop()
                        for y in step(x,h):
                            if y not in parents:parents[y]=[];stack.append(y)
                            parents[y].append(x)
                    goal=('X','S')
                    d={goal:0}
                    queue=deque([goal])
                    while queue:
                        x=queue.popleft()
                        for y in parents[x]:
                            if y not in d:d[y]=d[x]+1;queue.append(y)
                    return d
                common=distances(parse('(b(c(CB)))'))
                other=distances(parse(line.split(' is ')[1].rstrip('.')))
                def contains(t,p):
                    return t==p or (type(t)==tuple and (contains(t[0],p)or contains(t[1],p)))
                for k,s in opts:
                    pair=parse(s.split()[1])
                    x,=[y for y in step(initial) if contains(y,pair)]
                    def worst(y):return max(common.get(y,999),other.get(y,999))
                    assert worst(x)+1<=12
                    cost=3+min(worst(z) for y in step(x) for z in step(y))
                    if cost<=12:good.append(k)
            elif tag=='layerpacking':
                large_x='nonincreasing' in line
                # D for a same-parity pair. Either t=1 or t is the smaller/larger ratio in [0,1/4].
                assert (1-2*F(1,4))*(2-F(1,4))/(4*(1+F(1,4))**2)>=F(1,16)
                assert F(abs((1-2)*(2-1)),4*(1+1)**2)==F(1,16)
                for k,s in opts:
                    a,b,c=nums(s)
                    assert a<=9 and b<=24 and c<=16 and a+b+c<49
                    # Compare the radicand coefficient by coefficient against two squares.
                    below_x=a>=4 and b>=16 and c>=16
                    below_y=a>=9 and b>=18 and c>=9
                    assert below_x or below_y
                    dominant=9-a if large_x else 16-c
                    if dominant>0:
                        delta=F(dominant,14*16*2)
                        assert delta>0
                        bound=2*(1+delta)**2/delta**2
                        assert bound>0
                        good.append(k)
                    else:
                        assert (below_y if large_x else below_x)
                        # Each odd lattice has scale-independent mass, and a coarse point
                        # in finer units has even coordinates, at least one unit away.
                        for n in (2,3,6,17):
                            side=2**(n-2)
                            unit=F(1,2**n)
                            assert (2*side-1)*unit<F(1,2)<(2*side+1)*unit
                            assert side**2*unit**2==F(1,16)
                            assert all(((2*j+1)*2**d)%2==0 for d in (1,2,n)for j in (0,side-1))
            else:
                raise KeyError(tag)
            assert len(good)==1
            out+=good[0]
        assert len(out)==len(set(out))==2
        return out
    return check(spec)


def r52_leand(spec):
    def check(a):
        import re
        from functools import lru_cache
        from fractions import Fraction as F
        from itertools import product
        def nums(s):
            return tuple(map(int,re.findall(r'-?\d+',s.replace('−','-'))))
        tag=a['name']
        opts=a['options'].items()
        out=''
        for line in a['opening']:
            good=[]
            if tag=='stripdescent':
                t,=nums(line)
                @lru_cache(None)
                def close(i,D,n,s):
                    if not n:return D==1 and (i-s)%6<3
                    return any(all(close(2*i+d,u,n-1,s) or close(2*i+d+1,D-u,n-1,s)
                                   for u in range(1,D))for d in (0,1))
                for k,option in opts:
                    d,=nums(option)
                    j=6+d
                    def works(u,s):
                        return (close(j,u,2,s),close(j+1,13-u,2,s))
                    rows=[[works(u,s)for s in (0,t)]for u in range(1,13)]
                    assert all(any(z)for row in rows for z in row)
                    if all(any(all(pair)for pair in zip(*row))for row in rows):good.append(k)
            elif tag=='returnratios':
                from itertools import permutations
                t,=nums(line)
                steps={'X':(4,4),'Y':(7,11),'Z':(9,17)}
                def impossible(word,end):
                    seq=[steps[x] for x in word]+[end]
                    a,b,c,d=1,0,0,1
                    for A,B in seq:
                        a,b,c,d=A*a-B*c,A*b-B*d,a,b
                    assert c>0 and a*d-b*c==748*end[1]
                    x=F(a-d,2*c)
                    y=x
                    for A,B in seq:
                        assert y>0
                        y=A-B/y
                    assert y>0 and c*x+d>0 and (c*x+d)*y==a*x+b
                    # Q has its minimum at x. If that minimum is nonpositive the return can be reset to x.
                    low=c*x*x+(d-a)*x-b
                    assert (y>=x)==(low<=0)
                    return low>0
                endings=[(10,21),(t,(t-1)*(t-2)//2)]
                plans=[{p for p in permutations(steps) if impossible(p,end)}for end in endings]
                assert not plans[0]&plans[1] and all(len({p[0] for p in ps})>=2 for ps in plans)
                for k,option in opts:
                    first=option[-2]
                    if all(any(p[0]==first for p in ps)for ps in plans):good.append(k)
            elif tag=='foldedforces':
                n,=nums(line)
                e=n-8
                assert e in (0,1)
                # Half the log derivative of the full product. Each endpoint pair
                # contributes (1-u)^2, a center u, each other pair (u-v)^2.
                alpha=F(1+2*e,4)
                # Coefficients of D times alpha/(T-1)+1/(T+1)-(4+alpha)/(T+3).
                poly=tuple(alpha*a+b-(4+alpha)*c for a,b,c in
                           zip((1,4,3),(1,2,-3),(1,0,-1)))
                tests=[]
                for den in (5,9):
                    radii=[F(i,den)for i in range(1,5)]
                    old=[-1,1]+radii+[-v for v in radii]+[0]*e
                    assert len(set(old))==n+2
                    for x in old[2:]:
                        force=lambda v:sum(F(1)/(v-w)for w in old if w!=v)
                        assert force(x)==-force(-x)
                    ts=[(1-3*r*r)/(1+r*r)for r in radii]
                    assert all(-1<t<1 for t in ts) and ts==sorted(ts,reverse=True)
                    for t,r in zip(ts,radii):
                        assert (1-t)/(3+t)==r*r
                        dr=-2/(r*(3+t)**2)
                        extra=dr*force(r)-sum(1/(t-y)for y in ts if y!=t)
                        u=extra*(t*t-1)*(t+3)
                        assert poly[0]*t*t+poly[1]*t+poly[2]==u
                        tests.append((t,u))
                for k,option in opts:
                    a,b,c=nums(option)
                    assert a==-3 and a-b+c==-4
                    if (a,b,c)==poly:good.append(k)
                    else:assert all(a*t*t+b*t+c!=u for t,u in tests)
            elif tag=='driftestimate':
                n,=nums(line)
                def inverse(a,b,avg):
                    # Solve a cyclic convolution with a unit impulse. The design uses
                    # forward shifts, so the coefficients act as v_i times S^i.
                    h=[F((i==0)-(i==a)+(i==b))-avg for i in range(n)]
                    M=[[h[(i-j)%n]for j in range(n)]+[F(i==0)]for i in range(n)]
                    for j in range(n):
                        l=next(i for i in range(j,n)if M[i][j])
                        M[j],M[l]=M[l],M[j]
                        M[j]=[x/M[j][j]for x in M[j]]
                        for i in range(n):
                            if i!=j:M[i]=[u-M[i][j]*v for u,v in zip(M[i],M[j])]
                    q=[r[-1]for r in M]
                    assert all(sum(q[j]*h[(i-j)%n]for j in range(n))==(i==0)for i in range(n))
                    return q
                for k,option in opts:
                    a,b=nums(option)
                    p=inverse(a,b,F(0))
                    q=inverse(a,b,F(1,2*n))
                    assert min(p)<0 and sum(q)==2 and all(v-u==F(1,n) for u,v in zip(p,q))
                    if min(q)>=0:good.append(k)
                    else:
                        # Translate a single positive bump, sampled at the integers.
                        w=[q[-i%n]for i in range(n)]
                        assert min(w)<0 and sum(w)/2==1
                        assert all(w[i]-w[(i+a)%n]+w[(i+b)%n]-sum(w)/(2*n)==(i==0) for i in range(n))
            else:raise KeyError(tag)
            assert len(good)==1
            out+=good[0]
        assert len(out)==len(set(out))==2
        return out
    return check(spec)


def r52_leane(spec):
    def check(a):
        import re
        from fractions import Fraction as F
        from itertools import product
        def nums(s):return tuple(map(int,re.findall(r'-?\d+',s.replace('−','-'))))
        text='\n'.join(a.get('history',[]))
        out=''
        for opening in a['opening']:
            h,=nums(opening)
            good=[]
            if a['name']=='tracegluing':
                if text:
                    assert 'dimension 11' in text and 'A³×B^h' in text
                    assert 'wrapping from last to first' in text and 'trace 1' in text
                for label,s in a['options'].items():
                    req=set(nums(s))
                    leaf={sum(v)for v in product((1,-1),repeat=11)}
                    assert len(req)==4 and 1 in req and req<=leaf
                    def available(A):
                        return {t for t in A if any((t-h*v)%3==0 and abs((t-h*v)//3)in A for v in A|{-i for i in A})}
                    layer=available(req)
                    assert 1 in layer
                    if layer==req:
                        good.append(label)
                    else:
                        # Even starting from trace one, the weaker nested
                        # demands eventually encounter an unsupported trace.
                        while available(layer)!=layer:layer=available(layer)
                        assert 1 not in layer
            elif a['name']=='fiberdescent':
                if text:
                    assert '9−2h' in text and '0,2,2,5,5,5' in text
                for label,s in a['options'].items():
                    row=nums(s)
                    assert len(row)==6
                    def bound(r):return -1 if r<0 else row[r%6]+8*(r//6)
                    assert all(x>=y for x,y in zip(row,(0,2,2,5,5,5)))
                    assert all(bound(i)>=bound(i-1) for i in range(13))
                    # Nonempty rank loci have dimension >=0.  Negative upper
                    # bounds all mean the empty locus.  Work with entire profiles.
                    def trial(m):
                        d={j:bound(2*m-j)for j in range(1,2*m+4)}
                        e={j:max(-1,d[j+2],d[j+1]-h,d[j]-(9-2*h))for j in range(1,2*m+2)}
                        assert all(e[j]>=e[j+1]for j in range(1,2*m+1))
                        return all(e[j]<=bound(2*m-2-j)for j in e)
                    assert trial(1)
                    # m=4 includes slacks 0,1 and all six periodic interior
                    # cases 2..7.  For larger slack both finite sides rise by 8.
                    if all(trial(m)for m in range(2,5)):good.append(label)
            elif a['name']=='tracestability':
                if text:
                    assert 'τ(Y^(6/h))' in text and 'τ(X^h)' in text
                    assert 'τ(|X−I|^p)' in text and 'τ(|Z|^p)' in text
                r=F(6,h)
                assert h>1 and r>1
                for label,s in a['options'].items():
                    p=F(re.search(r'p=(\d+(?:/\d+)?)',s)[1])
                    assert p>1
                    # One eigenvalue n^a. Others n^(-a/(n-1)) normalize
                    # the determinant while converging uniformly to 1.
                    a0=F(1,h)
                    assert h*a0==1 and a0-1<0
                    err=p*a0-1
                    first=err<0
                    if first:assert p-h<0  # large-eigenvalue tail estimate
                    # Diagonal one-entry sequences corresponding to a paired
                    # trace of exactly one and r-moment of Y exactly one.
                    b=1/r
                    c=1-b
                    assert b*r==1 and b+c==1
                    second=p*c-1>=0
                    assert second==(1/p+1/r<=1)
                    if first and second:good.append(label)
            else:raise KeyError(a['name'])
            assert len(good)==1,(a['name'],h,good)
            out+=good[0]
        return out
    return check(spec)


def r52_leanf(spec):
    def check(a):
        import re
        from functools import lru_cache
        from itertools import combinations,product
        from collections import deque
        text='\n'.join(a.get('history',[]))
        def nums(s):return tuple(map(int,re.findall(r'-?\d+',s.replace('−','-'))))
        out=''
        if a['name']=='rollefork':
            first=frozenset((-2,-1,1,3,4,6))
            second=frozenset((-2,-1,1,3,8,9))
            if text:
                assert '−2,−1,1,3,4,6' in text and '−2,−1,1,3,8,9' in text
                assert '(0,1,13,h)' in text and '(0,1,7)' in text
                assert 'nine' in text and 'three distinct zeros' in text
            def witness(h,i):
                @lru_cache(None)
                def extra(s):
                    # Multiply the constant-coefficient operators on formal jets.
                    p=[1]
                    for v in s:p=[x-v*y for x,y in zip([0]+p,p+[0])]
                    def vanishes(data):
                        return len(p)<=len(data) and sum(x*y for x,y in zip(data,p))==0
                    return int(vanishes((0,1,13,h)))+int(vanishes((0,1,7)))
                @lru_cache(None)
                def gain(u,v):
                    if u==v:return 0
                    return extra(u)-1+max(gain(u|{x},v)for x in v-u)
                left=first-{i}
                assert extra(left)==0 and i in first&second
                # Compute the strongest common line at each possible branch point.
                possible=[]
                for n in range(len(left&second)+1):
                    for t in combinations(left&second,n):
                        b=frozenset(t)
                        bound=6+gain(frozenset(),b)
                        x=bound+gain(b,left)+extra(left)-1
                        y=bound+gain(b,second)
                        if min(x,y)>=3:possible.append(12-n)
                assert 12 in possible
                return min(possible)
            for line in a['opening']:
                h,=nums(line)
                scores={k:witness(h,nums(s)[0])for k,s in a['options'].items()}
                assert sorted(scores.values())==[9,11,11]
                out+=next(k for k in scores if scores[k]<=9)
        elif a['name']=='wordfork':
            w='aabbaabbaaa'
            fixed='aabbabaab'
            if text:
                assert w in text and fixed in text and 'XYYX' in text and 'seven' in text
            @lru_cache(None)
            def edges(t):
                result=set()
                for i in range(len(t)):
                    for j in range(i+1,len(t)+1):
                        x=t[i:j]
                        if t.startswith(x*3,i):result.add(t[:i]+x+t[i+3*len(x):])
                        for e in range(j+1,i+(len(t)-i)//2+1):
                            y=t[j:e]
                            if t.startswith(x+y+y+x,i):
                                result.add(t[:i]+y+x+x+y+t[i+2*len(x+y):])
                return result-{t}
            def dist(u,arcs):
                q=deque([u]);d={u:0}
                while q:
                    z=q.popleft()
                    for v in arcs[z]:
                        if v not in d:d[v]=d[z]+1;q.append(v)
                return d
            forward={};back={};todo=[w]
            while todo:
                u=todo.pop()
                if u in forward:continue
                forward[u]=edges(u);back.setdefault(u,set())
                for v in forward[u]:
                    back.setdefault(v,set()).add(u)
                    if v not in forward:todo.append(v)
            d1=dist(fixed,back)
            assert len(forward)==116
            for line in a['opening']:
                t=re.search(r'\b[ab]{5}\b',line)[0]
                d2=dist(t,back)
                scores={}
                for k,s in a['options'].items():
                    x,y,j=re.search(r'X=([ab]+), Y=([ab]+).*?(\d+)',s).groups()
                    i=int(j)-1
                    assert w.startswith(x+y+y+x,i)
                    u=w[:i]+y+x+x+y+w[i+2*len(x+y):]
                    assert u in forward[w]
                    d=dist(u,forward)
                    assert 1+max(d[fixed],d[t])<=7
                    scores[k]=1+min(d[z]+d1[z]+d2[z]for z in d.keys()&d1.keys()&d2.keys())
                assert sorted(scores.values())==[7,8,8]
                out+=next(k for k in scores if scores[k]<=7)
        elif a['name']=='coverresolution':
            dom=['AC','ABC','AB','AB','ABC','BC']
            shared='13A 15A 24A 25ABC 26BC 34AB 35AB 45AB 46B 56C'
            if text:
                assert ', '.join(dom) in text and shared in text and 'ten' in text
            def remove(f,i):
                carry={row for row in f if i not in dict(row)}
                choices=[[r-{(i,c)}for r in f if (i,c)in r]for c in dom[i-1]]
                candidates=set(carry)
                for pieces in product(*choices):
                    u=frozenset.union(*pieces)
                    if len(dict(u))==len(u):candidates.add(u)
                kept=frozenset(v for v in candidates if not any(z<v for z in candidates))
                return kept,len(kept-carry)
            @lru_cache(None)
            def cost(f,I):
                if frozenset()in f:return 0
                assert I
                return min(opening(f,I,i)for i in I)
            def opening(f,I,i):
                g,n=remove(f,i)
                return n+cost(g,I-{i})
            for line in a['opening']:
                special=re.search(r'\b12[AC]+\b',line)[0]
                tags=(special+' '+shared).split()
                rows=frozenset(frozenset(((int(t[0]),z),(int(t[1]),z)))for t in tags for z in t[2:])
                assert all(any(all(word[j-1]==c for j,c in r)for r in rows)for word in product(*dom))
                I=frozenset(range(1,7))
                scores={}
                for k,s in a['options'].items():
                    i,=nums(s)
                    g,n=remove(rows,i)
                    assert 1<n<5 and all(len(v)>=2 for v in g)
                    scores[k]=opening(rows,I,i)
                assert sorted(scores.values())==[10,11,11]
                out+=next(k for k in scores if scores[k]<=10)
        else:raise KeyError(a['name'])
        return out
    return check(spec)


def r52_leang(spec):
    def check(a):
        from itertools import product
        import re
        text='\n'.join(a.get('history',[]))
        out=''
        def degrees(p,L):
            # A squarefree polynomial's gcd with X^(p^i)-X counts all
            # irreducible factors of degrees dividing i, with their degrees.
            def rem(a,b):
                a=list(a)
                while len(a)>=len(b):
                    c=a[-1]
                    for i,v in enumerate(reversed(b)):a[-1-i]=(a[-1-i]-v*c)%p
                    while a and not a[-1]:a.pop()
                return a
            def gcd(a,b):
                while b and not b[-1]:b.pop()
                while b:
                    c=pow(b[-1],-1,p)
                    b=[x*c%p for x in b]
                    a,b=b,rem(a,b)
                return a
            f=[p-1]+[0]*9+list(L)+[1]
            assert len(gcd(f,[((i+1)*q)%p for i,q in enumerate(f[1:])]))==1
            z=[0,1];counts=[]
            for i in range(1,9):
                z=rem([z[k//p] if k%p==0 else 0 for k in range((len(z)-1)*p+1)],f)
                v=z+[0,0];v[1]=(v[1]-1)%p
                m=len(gcd(f,v))-1
                counts.extend([i]*((m-sum(j for j in counts if i%j==0))//i))
            if sum(counts)<16:counts.append(16-sum(counts))
            return counts
        for line in a['opening']:
            h=int(re.search(r'h=(\d)',line)[1])
            good=[]
            if a['name']=='factorcases':
                rows=['000111','000103','001003'] if h==0 else ['000001','000130','000021']
                for k,s in a['options'].items():
                    p=int(re.search(r'prime (\d)',s)[1])
                    digits=rows[[3,5,7].index(p)]
                    ls=degrees(p,map(int,digits))
                    if text:assert f'{h} {p} {digits} '+','.join(map(str,ls)) in text
                    D={0}
                    for n in ls:D|={u+n for u in D}
                    D={i for i in D if 1<=i<=8}
                    sq={d for d in D if 2*d<10}
                    add={d for d in D if 16-d<10}
                    assert sq and add
                    if sq|add==D:good.append(k)
            elif a['name']=='liftpencil':
                if text:assert '(w,v,u,u+v+w,hu+v−w)' in text
                T=list(product(range(3),repeat=3))
                def move(t):
                    u,v,w=t
                    return w,v,u,(u+v+w)%3,(h*u+v-w)%3
                def unit(y,d):return all((z+r)%3 for z,r in zip(y,d))
                assert all(any(unit(y,move(t))for t in T)for y in product(range(3),repeat=4))
                for k,s in a['options'].items():
                    form=re.search(r'ℓ\(t\)=(\S+)',s)[1]
                    coeff={'u−w':(1,0,-1),'v':(0,1,0),'u+v+w':(1,1,1)}[form]
                    U=[move(t)for t in T if sum(a*b for a,b in zip(coeff,t))%3==0]
                    ok=[any(unit(y+(0,),d)for d in U)for y in product((1,2),repeat=4)]
                    assert sum(ok)in (12,16)
                    if all(ok):good.append(k)
            else:raise KeyError(a['name'])
            assert len(good)==1
            out+=good[0]
        return out
    return check(spec)


def r52_paper(spec):
    def check(spec):
        from functools import lru_cache
        from itertools import product, permutations, combinations
        from collections import Counter
        from math import comb
        from fractions import Fraction as Q
        from re import fullmatch, findall
        tag=spec['name']
        rows=[]
        def unique(r):
            low=min(r.values())
            (key,)=[k for k,v in r.items() if v==low]
            rows.append(key)
        menu=spec['options']
        if tag=='prisms':
            axes='xyz'
            marked={(i,j,2) for i,j in product((0,4),repeat=2)}
            marked.update((i,2,j) for i,j in product((0,4),repeat=2) if (i,j)!=(4,4))
            marked.update((2,i,j) for i,j in product((0,4),repeat=2) if (i,j)!=(0,4))
            # For each new control index k, half restriction averages over the old
            # binomial indices. Coefficients on the right half are reflected.
            def weights(h,k):
                if h==2:
                    return {k:Q(1)}
                n=k if h==0 else 4-k
                return {(j if h==0 else 4-j):Q(comb(n,j),2**n) for j in range(n+1)}
            minimum={}
            for state in product(range(3),repeat=3):
                least=1
                for inds in product(range(5),repeat=3):
                    a,b,c=[weights(h,k) for h,k in zip(state,inds)]
                    mass=sum(a.get(i,0)*b.get(j,0)*c.get(k,0) for i,j,k in marked)
                    least=min(least,1-2*mass)
                minimum[state]=least
            assert min(v for t,v in minimum.items() if 2 not in t)==Q(1,4)
            assert {t for t,v in minimum.items() if 2 in t and v>=0}=={(1,2,1),(2,0,1)}
            for opening in spec['opening']:
                t=fullmatch(r'The archived prism proof covers xy = ([01])\1\.',opening)
                h=int(t.group(1))
                def split(s,i):
                    assert s[i]==2
                    return 1+sum(cost(s[:i]+(bit,)+s[i+1:]) for bit in range(2))
                @lru_cache(None)
                def cost(s):
                    if minimum[s]>=0 or s[:2]==(h,h):
                        return 0
                    return min(split(s,i) for i in range(3) if s[i]==2)
                tests={k:split((2,2,2),axes.index(fullmatch(r'Bisect in ([xyz])\.',v)[1])) for k,v in menu.items()}
                assert sorted(tests.values())==[5,6,6]
                # A fixed second direction in both branches always wastes one split.
                for i,j in permutations(range(3),2):
                    assert 1+sum(split(tuple(bit if x==i else 2 for x in range(3)),j) for bit in range(2))==6
                unique(tests)
        elif tag=='cofactors':
            alphabet='UVWT'
            cols='abcd'
            def pair(al,x,y):
                return ''.join(z for z in al if z in (x,y))
            for opening in spec['opening']:
                h=fullmatch(r'The distinguished column in the earlier UV calculation was ([bc])\.',opening)[1]
                bank={'UV':[pair(cols,h,c) for c in cols if c!=h],
                      'UW':['ab','ac','ad'],'UT':['ac','ad','bd'],
                      'VW':['ab','ac','ad'],'VT':['ab','ad','cd'],'WT':['bc','bd','cd']}
                values={}
                for k,v in menu.items():
                    r=fullmatch(r'Expand in row ([UVW])\.',v)[1]
                    others=alphabet.replace(r,'')
                    def needed(c,s):
                        group=pair(alphabet,r,s)
                        return {(group,pair(cols,c,z)) for z in cols if z!=c and pair(cols,c,z) not in bank[group]}
                    opt=[];separate=[]
                    for choice in product(others,repeat=4):
                        req=[needed(c,s) for c,s in zip(cols,choice)]
                        opt.append(len(set.union(*req)))
                        separate.append(sum(map(len,req)))
                    assert len(opt)==81 and min(separate)==3
                    if min(opt)==2:
                        assert opt.count(2)==1
                    values[k]=min(opt)
                assert sorted(values.values())==[2,3,3]
                unique(values)
        elif tag=='landings':
            for opening in spec['opening']:
                first=int(fullmatch(r'The throw at beat zero has height ([48])\.',opening)[1])
                tests={}
                for key,option in menu.items():
                    nxt=int(fullmatch(r'Set the next height to ([126])\.',option)[1])
                    remaining=[1,1,2,2,4,4,6,8,8]
                    for v in [first,nxt,1]:
                        remaining.remove(v)
                    counts=Counter()
                    for rest in sorted(set(permutations(remaining))):
                        seq=(first,nxt)+rest[:3]+(1,)+rest[3:]
                        to=tuple((i+h)%9 for i,h in enumerate(seq))
                        if len(set(to))!=9:
                            continue
                        seen=set()
                        i=0
                        while i not in seen:
                            seen.add(i)
                            i=to[i]
                        single=len(seen)==9
                        spaced=not any(h>=6 and seq[to[i]]>=6 for i,h in enumerate(seq))
                        counts.update(all=1,orbit=single,safety=spaced,both=single and spaced)
                    assert counts['orbit'] and counts['safety'] and counts['both']<=1
                    tests[key]=-counts['both']
                assert sorted(tests.values())==[-1,0,0]
                unique(tests)
        elif tag=='wireweights':
            baseline=set('U3 V2 V3 W1 W2 X1 X2 aW aX bU bV bX cW cX'.split())
            for opening in spec['opening']:
                allowed=baseline|{fullmatch(r'The extra wire accepted in the diagram was (c[UV])\.',opening)[1]}
                triples=[]
                for p in permutations("UVWX",3):
                    for q in permutations("123"):
                        arcs={x+y for x,y in zip('abc',p)} | {x+y for x,y in zip(p,q)}
                        if arcs<=allowed:
                            parity=sum(a>b for i,a in enumerate(q) for b in q[i+1:])%2
                            triples.append((arcs,parity))
                assert len(triples)==12
                tests={}
                for k,s in menu.items():
                    marks=set(findall(r'[abc][UVWX]|[UVWX][123]',s))
                    assert len(marks)==3 and marks<=baseline
                    tests[k]=sum((len(arcs&marks)+d)%2 for arcs,d in triples)
                assert sorted(tests.values())==[0,1,2]
                unique(tests)
        elif tag=='normorders':
            def reachable(p):
                start=tuple(range(1,10))
                todo=[start];seen={start}
                while todo:
                    t=todo.pop()
                    for i in range(8):
                        if p[t[i]-1]<p[t[i+1]-1]:
                            z=t[:i]+(t[i+1],t[i])+t[i+2:]
                            if z not in seen:
                                seen.add(z)
                                todo.append(z)
                return seen
            a=reachable((3,5,2,8,7,6,10,9,4))
            for opening in spec['opening']:
                tau=Q(fullmatch(r'The recorded value of t is (\d+(?:/\d+)?)\.',opening)[1])
                b=reachable((5,4,tau,7,6,9,2,10,8))
                assert len(a)==len(b)
                tests={}
                for k,v in menu.items():
                    f=tuple(map(int,fullmatch(r'Relabel the variables by (\d{9})\.',v)[1]))
                    assert set(f)==set(range(1,10))
                    tests[k]=len({tuple(f[z-1] for z in r)for r in a}^b)
                assert tests and min(tests.values())==0
                unique(tests)
        elif tag=='tails':
            # When the second window falls just short of the first, subtract to
            # isolate the first term. In the remaining even/even case both window
            # polynomials vanish at -1. The alternating logarithmic witness is
            # slow enough to separate the strict summability threshold.
            for opening in spec['opening']:
                t=int(fullmatch(r'The index set for this estimate uses t = (\d+)\.',opening)[1])
                tests={}
                for k,v in menu.items():
                    r,s,p=fullmatch(r'Take r = (\d+), s = (\d+), p = (t|5-t|2t)\.',v).groups()
                    r,s,p=int(r),int(s),{'t':t,'5-t':5-t,'2t':2*t}[p]
                    assert r==s+1 or r%2==s%2==0
                    tests[k]=int(r!=s+1 or p<=2)
                assert min(tests.values())==0
                unique(tests)
        elif tag=='weaklinks':
            # All probabilities are thousandths. Evaluate the signed independence
            # polynomial on every subset, using the same 1000^8 denominator.
            for opening in spec['opening']:
                t=int(fullmatch(r'The other endpoint of the pending edge was vertex (\d+)\.',opening)[1])
                graph=[{(i-1)%8,(i+1)%8} for i in range(8)]
                for x,y in [(0,2),(1,4),(t-1,6)]:
                    graph[x].add(y)
                    graph[y].add(x)
                subsets=[set(i for i in range(8) if (mask>>i)&1) for mask in range(256)]
                independent=[I for I in subsets if all(not graph[i]&I for i in I)]
                tests={}
                for k,v in menu.items():
                    h=int(fullmatch(r'Improve the bound at vertex (\d+)\.',v)[1])-1
                    def val(A):
                        return sum((-1)**len(I)*1000**(8-len(I))*215**len(I-{h})*(137 if h in I else 1)
                                   for I in independent if I<=A)
                    assert min(map(val,subsets[:-1]))>0
                    score=val(subsets[-1])
                    assert score!=0
                    tests[k]=int(score<0)
                assert min(tests.values())==0
                unique(tests)
        elif tag=='rosettes':
            def designs(n,pool,amount):
                # Divide P(x)=sum x^s by Phi_n. The vector of coefficients is low first.
                phi={60:{16:1,14:1,10:-1,8:-1,6:-1,2:1,0:1},48:{16:1,8:-1,0:1}}[n]
                for t in combinations(pool,amount):
                    if min(b-a for a,b in zip(t,t[1:]+(t[0]+n,)))<2:
                        continue
                    p=[int(i in t)for i in range(n)]
                    for i in range(n-1,15,-1):
                        c=p[i]
                        for deg,value in phi.items():
                            p[i-16+deg]-=c*value
                    if not any(p):
                        yield t
            squares=list(designs(60,(4,5,12,14,18,27,28,34,35,42,44,58),4))
            pentagons=list(designs(48,(1,3,6,7,9,14,17,25,27,28,31,33,38,39,41),6))
            def space(A,B):
                return min(min((a-b)%12,(b-a)%12)for a in A for b in B)
            assert (len(squares),len(pentagons))==(9,20)
            for opening in spec['opening']:
                t=int(fullmatch(r'The first pentagon has offset (\d+)\.',opening)[1])
                tests={}
                for k,v in menu.items():
                    h=int(fullmatch(r'Use the square at offset (\d+)\.',v)[1])
                    clear=[space(A,B)for A in squares for B in pentagons if h in A and t in B]
                    assert max(clear)>=1
                    tests[k]=int(max(clear)<2)
                assert min(tests.values())==0
                unique(tests)
        elif tag=='slopeforms':
            # A strip is exhausted by advancing the left endpoint, the right
            # endpoint, or both. Tiles have nonnegative end slopes.
            def strips(i,j,m):
                if i==j==m:
                    yield ()
                    return
                for a,b in ((0,1),(1,0),(1,1)):
                    if i+a<=j+b<=m and i+a<=m:
                        for rest in strips(i+a,j+b,m):
                            yield ((j-i,j+b-i-a,a==b),)+rest
            for text in spec['opening']:
                weight={'Use the same mass for every tile, namely one.':1,
                        'Use mass equal to twice the Euclidean area of each tile.':2}[text]
                def measure(t,plus):
                    d=A=D=B=0
                    for a,b,isquad in t:
                        a+=plus
                        b+=plus
                        A+=a+b
                        if isquad:
                            d+=1
                            D+=a+b
                        B+=(a*a+b*b)*(weight if isquad else 1)
                    return d,A,D,B
                tests={}
                for k,v in menu.items():
                    u,w=map(int,fullmatch(r'Take \(u,v\) = \((-?\d+),(-?\d+)\)\.',v).groups())
                    # The two columns (d,D)=(1,0),(1,2) span both parameters.
                    # The test includes those witnesses and several larger strips.
                    bad=0
                    for m in range(1,6):
                        for t in strips(0,0,m):
                            d,A,D,B=measure(t,0)
                            bad+=measure(t,1)!=(d,A+4*m-2*d,D+2*d,B+4*m+2*A+u*d+w*D)
                    tests[k]=int(bad>0)
                assert min(tests.values())==0
                unique(tests)
        elif tag=='cutedges':
            # Encode simple edges as unordered pairs, contract onto the earlier
            # letter, and ignore isolated vertices in the terminal test.
            @lru_cache(None)
            def terminal(G):
                if not G:
                    return True
                for i in sorted(set(''.join(G))):
                    nbr=[e.replace(i,'') for e in G if i in e]
                    if all(''.join(sorted(x)) in G for x in combinations(nbr,2)):
                        return terminal(tuple(e for e in G if i not in e))
                return False
            def branch(G,e):
                a,b=e
                without=tuple(x for x in G if x!=e)
                smaller=tuple(sorted({''.join(sorted(x.replace(b,a))) for x in without}))
                return without,smaller
            @lru_cache(None)
            def possible(G,n):
                return terminal(G) or (n>0 and any(all(possible(H,n-1) for H in branch(G,e)) for e in G))
            for text in spec['opening']:
                extra=fullmatch(r'The edge bd is (absent|present)\.',text)[1]=='present'
                G=tuple(sorted('ab ad af ag bc be bf cd ce cf cg de ef'.split()+['bd']*extra))
                tests={}
                for k,v in menu.items():
                    e=fullmatch(r'Split on edge ([a-g]{2})\.',v)[1]
                    assert e in G
                    child=branch(G,e)
                    assert not any(terminal(H)for H in child)
                    tests[k]=int(not all(possible(H,2)for H in child))
                assert min(tests.values())==0
                unique(tests)
        else:
            raise ValueError(tag)
        assert len(rows)==2 and rows[0]!=rows[1]
        return ''.join(rows)
    return check(spec)


def r52_paperb(spec):
    def check(spec):
        from functools import lru_cache
        from itertools import product, permutations, combinations
        from collections import Counter
        from math import comb
        from fractions import Fraction as Q
        from re import fullmatch, findall
        tag=spec['name']
        rows=[]
        def unique(r):
            low=min(r.values())
            (key,)=[k for k,v in r.items() if v==low]
            rows.append(key)
        menu=spec['options']

        if tag=='tangentslots':
            # The proof uses Laurent coefficients. Independently test that the eight
            # quotient values have vanishing fifth differences on the unit grid.
            slopes={-8,-6,-4,-2,2,3,6,9}
            den=[(-1)**(7-i)*5040//comb(7,i) for i in range(8)]
            for text in spec['opening']:
                t=int(fullmatch(r'The entry recorded at node zero was (\d+)\.',text)[1])
                tests={}
                for k,v in menu.items():
                    h=int(fullmatch(r'Enter (-?\d+) at node five\.',v)[1])
                    assert h in slopes and t in slopes and h!=t
                    flags=[0,0,0]
                    for sub in permutations(sorted(slopes-{t,h})):
                        values=(t,*sub[:4],h,*sub[4:])
                        dif=[x*d for x,d in zip(values,den)]
                        for _ in range(5):
                            dif=[b-a for a,b in zip(dif,dif[1:])]
                        mom=[sum(i**p*d for i,d in enumerate(values))==0 for p in (1,2)]
                        assert all(mom)==(not any(dif))
                        flags[0]+=mom[0]
                        flags[1]+=mom[1]
                        flags[2]+=all(mom)
                    assert min(flags[:2])>0
                    tests[k]=int(not flags[-1])
                assert min(tests.values())==0
                unique(tests)
        elif tag=='midpointnets':
            base={(0,0),(0,12),(12,0)}
            pool=((0,2),(0,6),(0,10),(2,2),(2,4),(2,8),(4,0),(4,2),
                  (4,6),(4,8),(6,2),(6,6),(8,0),(8,4),(10,0),(10,2))
            admissible=[]
            for S in combinations(pool,4):
                sums={(a+b,c+d) for (a,c),(b,d) in combinations(base.union(S),2)}
                if all((2*x,2*y)in sums for x,y in S):
                    admissible.append((S,sums))
            for text in spec['opening']:
                t=tuple(map(int,fullmatch(r'The recorded target is \((\d+),(\d+)\)\.',text).groups()))
                required={(2*x,2*y)for x,y in (t,(3,3),(5,1))}
                tests={}
                for k,v in menu.items():
                    h=tuple(map(int,fullmatch(r'Include \((\d+),(\d+)\)\.',v).groups()))
                    valid=[s for a,s in admissible if h in a]
                    assert all(any(required-{r}<=s for s in valid)for r in required)
                    tests[k]=int(not any(required<=s for s in valid))
                assert min(tests.values())==0
                unique(tests)
        elif tag=='pairing19':
            for text in spec['opening']:
                a,b=map(int,fullmatch(r'The accepted pair was \((\d+),(\d+)\)\.',text).groups())
                tests={}
                for k,v in menu.items():
                    c,d=map(int,fullmatch(r'Pair (\d+) with (\d+)\.',v).groups())
                    available=set(range(1,19))-{a,b,c,d}
                    assert len(available)==14 and b-a==8 and d-c==4
                    tally=Counter()
                    def visit(E,remaining,sums):
                        if not E:
                            tally[0 not in sums,len(set(sums))==9]+=1
                            return
                        left=min(E)
                        for delta in remaining:
                            right=left+delta
                            if right in E:
                                visit(E-{left,right},remaining-{delta},sums+[(left+right)%19])
                    visit(available,{1,2,3,5,6,7,9},[(a+b)%19,(c+d)%19])
                    assert tally[False,True] and tally[True,False]
                    tests[k]=int(tally[True,True]==0)
                assert min(tests.values())==0
                unique(tests)
        elif tag=='movingcuts':
            # Band mass perturbations are (u,v-u,-v), so A=u+v and B=v-u.
            # An exponentially small estimate kills exactly one linear direction.
            # A witness in its nullspace can spend the ordinary n^-5 tolerance.
            for text in spec['opening']:
                t=Q(fullmatch(r'The recorded parameter is t = (1/2|2)\.',text)[1])
                exponents=[t,1/t]
                tests={}
                for k,v in menu.items():
                    e,h=fullmatch(r'Take X = (A-B|A\+B|A) and Y = (A-B|A\+B|B)\.',v).groups()
                    op={'A-B':(2,0),'A+B':(0,2),'A':(1,1),'B':(-1,1)}
                    (a,b),(c,d)=op[e],op[h]
                    assert a*d!=b*c and min(exponents)<1<max(exponents)<3
                    witness=(b,-a)
                    assert a*witness[0]+b*witness[1]==0
                    assert 0<abs(c*witness[0]+d*witness[1])<=4
                    tests[k]=int(any(z and q>=1 for z,q in zip(witness,exponents)))
                assert min(tests.values())==0
                unique(tests)
        elif tag=='roottallies':
            def distributions(n,k):
                if k==1:
                    yield (n,)
                    return
                for i in range(n+1):
                    for tail in distributions(n-i,k-1):
                        yield (i,)+tail
            limits=(-3,-1,0,1,3)
            def sig(t,S):
                return sum(q*(-1)**sum(b in S for b in limits[i:])for i,q in enumerate(t))
            def multiply(p,r):
                w=[0]*(len(p)+len(r)-1)
                for i,a in enumerate(p):
                    for j,b in enumerate(r):
                        w[i+j]+=a*b
                return w
            examples=((-4,-5,-6),(-2,Q(-3,2),Q(-5,2)),(Q(-1,2),Q(-1,3),Q(-2,3)),
                      (Q(1,2),Q(1,3),Q(2,3)),(2,Q(3,2),Q(5,2)),(4,5,6))
            def realize(t):
                if max(t)>3:
                    return False
                for adds in ([()] if sum(t)==10 else [(1,-1),(-1,-2)]):
                    p=[1]
                    for n,B in zip(t,examples):
                        for a in B[:n]:
                            p=multiply(p,[-a,1])
                    for b in adds:
                        p=multiply(p,[b*b+1,-2*b,1])
                    if len(p)==11 and 0 not in p and sum(a*b<0 for a,b in zip(p,p[1:]))==6:
                        return True
                return False
            pool=[t for total in (6,10) for t in distributions(total,6)
                  if sum(t[:3])<=4 and sum(t[3:])<=6 and sum(t[:3])%2==0
                  and sig(t,(-3,-1,3))==0 and sig(t,(-3,-1,0))==6]
            for text in spec['opening']:
                value=int(fullmatch(r'The tally for \(-3,1\) is (\d+)\.',text)[1])
                tests={}
                for k,v in menu.items():
                    info=fullmatch(r'The tally for \(([-0-9,]+)\) is (-?\d+)\.',v)
                    points=tuple(map(int,info[1].split(',')))
                    good=[t for t in pool if sig(t,(-3,1))==value and sig(t,points)==int(info[2])]
                    assert any(realize(t)for t in good)
                    failing=[t for t in good if sum(t)<10]
                    assert not failing or any(realize(t)for t in failing)
                    tests[k]=int(bool(failing))
                unique(tests)
        elif tag=='stripproof':
            start=(2,2,1,0,0)
            factors=('H1','H2','V2','H3','V3')
            def solve(target):
                @lru_cache(None)
                def following(shape,item):
                    axis=item[0]
                    n=int(item[1])
                    out=set()
                    for idx in combinations(range(5+n-1),n):
                        sizes=Counter(v-i for i,v in enumerate(idx))
                        if axis=='V' and len(sizes)<n:
                            continue
                        new=tuple(v+sizes[i] for i,v in enumerate(shape))
                        if any(a>b for a,b in zip(new,target)) or tuple(sorted(new,reverse=True))!=new:
                            continue
                        if axis=='H' and any(shape[i]<new[i+1]for i in range(4)):
                            continue
                        out.add(new)
                    return out
                entry={}
                for order in permutations(factors):
                    current={start}
                    sizes=[]
                    for item in order:
                        current=set().union(*(following(p,item)for p in current))
                        sizes.append(len(current))
                    assert current=={target}
                    entry.setdefault(order[0],[]).append((max(sizes),order,sizes))
                return {k:min(v)for k,v in entry.items()}
            for text in spec['opening']:
                m=fullmatch(r'The target shape is \(([0-9,]+)\)\.',text)
                target=tuple(map(int,m[1].split(',')))
                table=solve(target)
                tests={}
                for k,v in menu.items():
                    pos=fullmatch(r'Expand ([HV][123]) first\.',v)[1]
                    best=table[pos]
                    assert best[2][0]<=10
                    tests[k]=int(best[0]>10)
                assert min(tests.values())==0
                unique(tests)
        elif tag=='signedlifts':
            # Necessity is by the exact coefficient recurrence for both signs.
            # Check failures by real two-element posets in addition.
            for text in spec['opening']:
                flag=int(fullmatch(r'The parity tag stored for the whole diagram was (\d+)\.',text)[1])
                tests={}
                for k,v in menu.items():
                    loc,cond=fullmatch(r'Count (earlier|later) positions with sign (equal|opposite) to their color\.',v).groups()
                    def admits(a,b,m):
                        for seq in (((0,a),),((1,b),),((0,a),(1,b))):
                            for signs in product((-1,1),repeat=len(seq)):
                                val=0
                                for i,((_,y),s)in enumerate(zip(seq,signs)):
                                    num=sum((j<i if loc=='earlier' else j>i)
                                        and ((signs[j]==(-1)**color)==(cond=='equal'))
                                        for j,(color,_)in enumerate(seq))
                                    val+=s*2**(len(seq)-1-i)*3**num*y
                                if val>2**len(seq)*m:return False
                        return True
                    # For a two-element chain the upper color is +1.
                    bad=0
                    for a,b,m in product(range(-4,5),range(-4,5),[1,2]):
                        h=Q(abs(b),2)
                        actual=h+abs(Q(a,2)-(-1)**flag*h/2)<=m
                        bad+=admits(a,b,m)!=actual
                    consistent=loc=='earlier' and all(3**int((sign==color)==(cond=='equal'))==
                        2-sign*color*(-1)**flag for sign,color in product((-1,1),repeat=2))
                    assert consistent==(bad==0)
                    tests[k]=int(not consistent)
                unique(tests)
        else:
            raise ValueError(tag)
        assert len(rows)==2 and rows[0]!=rows[1]
        return ''.join(rows)
    return check(spec)


def r52_paperc(spec):
    def check(spec):
        from functools import lru_cache
        from itertools import product, permutations, combinations
        from collections import Counter
        from math import comb
        from fractions import Fraction as Q
        from re import fullmatch, findall
        tag=spec['name']
        rows=[]
        def unique(r):
            (key,)=[k for k,v in r.items() if v==min(r.values())]
            rows.append(key)
        menu=spec['options']

        if tag=='conesplits':
            # Use explicit ray triples, independent of the recurrence on Gram entries.
            import re
            a,b,c,d=[tuple(map(int,g.split(','))) for g in re.findall(
                r'\(([-\d]+,[-\d]+,[-\d]+)\)',spec['history'][0].replace('−','-'))]
            mats=[((s[0],t[0],t[2]),(t[0],s[1],t[1]),(t[2],t[1],s[2])) for s,t in ((a,c),(b,d))]
            E=((1,0,0),(0,1,0),(0,0,1))
            def children(r,i,j):
                mid=tuple(x+y for x,y in zip(r[i],r[j]))
                return [tuple(mid if k==index else v for k,v in enumerate(r)) for index in (i,j)]
            @lru_cache(None)
            def leaves(m,r,h):
                if all(sum(u[i]*m[i][j]*v[j] for i in range(3) for j in range(3))>=0
                       for u in r for v in r):return 1
                if not h:return float('inf')
                return min(sum(leaves(m,c,h-1) for c in children(r,i,j)) for i,j in combinations(range(3),2))
            for text in spec['opening']:
                h={'three':3,'four':4}[fullmatch(
                    r'Each chain from root to leaf may use at most (three|four) splits\.',text)[1]]
                cost={}
                for k,v in menu.items():
                    i,j=map('UVW'.index,fullmatch(r'Split at ([UVW]) and ([UVW])\.',v).groups())
                    cost[k]=sum(leaves(m,t,h-1)for m in mats for t in children(E,i,j))
                assert min(cost.values())<float('inf')
                unique(cost)
            leaves.cache_clear()
        elif tag=='sidecredits':
            # Check the sufficient chain rule and exhibit an actual entropy violation
            # for each bad ordering. Compare products of cell counts, with no logarithms.
            def refute(j):
                seen=[]
                u=2
                while u>=2 and u not in seen:
                    seen.append(u)
                    u=j[u]
                if u<2:return False
                cycle=seen[seen.index(u):]
                m=len(cycle)
                support=[]
                for a,b in product(range(m),repeat=2):
                    r=[a,a]+[0]*7
                    for t,i in enumerate(cycle):r[i]=(b+t*a)%m
                    support.append(r)
                def power(*ids):
                    # exp(n H) for uniform samples (including repetitions).
                    sizes=Counter(tuple(r[i] for i in ids) for r in support)
                    n=len(support)
                    den=1
                    for c in sizes.values():den*=c**c
                    return Q(n**n,den)
                index=power(0,1)
                for i in range(2,9):
                    t=j[i]
                    index*=power(i)*power(t)*power(0,i,t)/(power(i,t)*power(0,t))
                return index<power(*range(9))
            for text in spec['opening']:
                k=int(fullmatch(r'The previously retained term uses index (\d) as its conditioning index\.',text)[1])
                tests={}
                for key,v in menu.items():
                    j=[None,None,k]+list(map(int,findall(r'\d',v)))
                    assert len(j)==9 and sorted(j[3:])==[1,2,3,3,6,7]
                    settled={0,1}
                    for _ in range(7):
                        settled.update(i for i in range(2,9) if j[i] in settled)
                    bad=refute(j)
                    assert bad==(len(settled)<9)
                    tests[key]=int(bad)
                unique(tests)
        elif tag=='jettransport':
            # Direct evaluation on a spanning jet basis. All entries below are exact.
            # At each s the difference is determined by derivatives through order two.
            # Substitution of 1,p,q,p²,pq,q² gives polynomials of degree at most two.
            for text in spec['opening']:
                m=int(fullmatch(r'The first strip was sampled with setting m=(\d)\.',text)[1])
                tests={}
                for key,v in menu.items():
                    x,y,z=map(int,fullmatch(r'Use J\(s\)=(\d+)s²([+-]\d+)s([+-]\d+)\.',v.replace('−','-')).groups())
                    bad=0
                    for s in (Q(1,3),Q(1,2),Q(2,3)):
                        a=5*m*s+4-m
                        # Zeroth edge derivative, first and second tangential derivatives,
                        # first transverse sample and its derivative, second oblique sample,
                        # final coefficient obtained directly from the six test polynomials.
                        f=3*s+1
                        g=2*f
                        b=s-1
                        c=2-3*s
                        cases=((1,0,0,0,0,0,0),(s,1,0,a,5*m,c,g),(0,0,0,1,0,0,10),
                               (s*s,2*s,2,2*s*a,2*a+10*m*s,b*b+2*s*c,f*f+2*s*g),
                               (0,0,0,s,1,b,10*s-2*f),(0,0,0,0,0,1,4))
                        for f0,f1,f2,l,dl,val,raw in cases:
                            u=l+s*f0
                            du=dl+f0+s*f1
                            got=4*val+(2-10*s)*(du-f0-s*f1)+10*(u-s*f0)+(18*s-46)*f1+(x*s*s+y*s+z)*f2/2
                            bad+=got!=raw
                    tests[key]=bad
                assert min(tests.values())==0
                unique(tests)
        elif tag=='firefront':
            edges=[tuple(map(int,e))for e in findall(r'\((\d+),(\d+)\)',spec['history'][1])]
            vertices=set(range(15))
            def spread(burnt,protected):
                return burnt|({u for e in edges for u,v in (e,e[::-1]) if v in burnt}-protected)
            def tail(burnt,protected):
                while True:
                    following=spread(burnt,protected)
                    if following==burnt:return len(burnt)
                    burnt=following
            costs={}
            for k,text in menu.items():
                i=int(fullmatch(r'Protect ([123])\.',text)[1])
                f=spread({0},{i})
                assert len(f)==3
                cases=[]
                for j in sorted(vertices-f-{i}):
                    p={i,j}
                    g=spread(f,p)
                    def value(z):
                        live=g|({z}-p)
                        return min(tail(live,p|{l}) for l in vertices-live-p)
                    cases.append((value(10),value(13)))
                costs[k]=[max(map(min,zip(*cases))),min(map(max,cases))]
            for text in spec['opening']:
                h=fullmatch(r'The report comes just (before|after) the second placement\.',text)[1]
                unique({k:z[int(h=='after')] for k,z in costs.items()})
        else:
            raise ValueError(tag)
        assert len(rows)==2 and rows[0]!=rows[1]
        return ''.join(rows)
    return check(spec)


def r52_paperd(spec):
    def check(spec):
        from itertools import permutations, combinations, product
        from functools import lru_cache
        from fractions import Fraction as Q
        from re import fullmatch, findall
        from collections import Counter
        tag=spec['name']
        menu=spec['options']
        found=[]
        def winner(ok):
            (one,)=ok
            found.append(one)
        if tag=='unitrows':
            # Check via actual substitution, independently from the flag of unit minors.
            raw=spec['history'][0].replace('−','-')
            system=dict(zip('JKLMNT',[tuple(map(int,t.split(','))) for t in findall(r'\(([-\d,]+)\)',raw)]))
            assert len(system)==6 and all(len(v)==6 for v in system.values())
            def proofs(rows,cols,partial):
                if not cols:
                    yield partial
                    return
                j='xyzuvw'.index(cols[0])
                for r,u in rows.items():
                    if abs(u[j])!=1 or (not partial and r not in 'JKL'):
                        continue
                    new={t:tuple(a-u[j]*v[j]*b for a,b in zip(v,u)) for t,v in rows.items() if t!=r}
                    yield from proofs(new,cols[1:],partial+r)
            def leads(s):
                return {p[:3] for p in proofs(system,'xyz'+s,'')}
            fixed=leads('wuv')
            for t in spec['opening']:
                alt=fullmatch(r'The alternative ending is ([uvw],[uvw],[uvw])\.',t)[1].replace(',','')
                good={p[0] for p in fixed&leads(alt)}
                winner(k for k,v in menu.items() if fullmatch(r'Start with row ([JKL])\.',v)[1] in good)
        elif tag=='middlescale':
            def triples(s):
                return [tuple(map(int,v.split(',')))for v in findall(r'\((\d+,\d+,\d+)\)',s)]
            x,z=triples(spec['history'][0])
            def bound(a,b,c):
                return sum(a)+sum(b)==sum(c) and all(
                    (i+j>=3 or c[i+j]<=a[i]+b[j]) and (i+j<2 or c[i+j-2]>=a[i]+b[j])
                    for i,j in product(range(3),repeat=2))
            def diagonal(a,b,c):
                return any(tuple(sorted((v+w for v,w in zip(p,b)),reverse=True))==c for p in permutations(a))
            for t in spec['opening']:
                h=int(fullmatch(r'The largest scale of Y is h = (\d+)\.',t)[1])
                ys=[(h,m,16-h-m)for m in range(h+1)if 0<=16-h-m<=m]
                good=[]
                for k,text in menu.items():
                    a,b=triples(text)
                    assert any(diagonal(x,y,a)for y in ys) and any(diagonal(z,y,b)for y in ys)
                    possible=[y for y in ys if bound(x,y,a) and bound(y,z,b)]
                    witness=[y for y in ys if diagonal(x,y,a) and diagonal(z,y,b)]
                    assert witness==possible
                    if witness:good.append(k)
                winner(good)
        elif tag=='strengthening':
            # Test barycentric coordinates for each triangle, without rounding.
            def data(s):
                return [tuple(map(int,u.split(',')))for u in findall(r'\(([-\d]+(?:,[-\d]+)+)\)',s.replace('−','-'))]
            matrices=dict(zip(['Ash','Birch','Elm'],data(spec['history'][1])))
            indices=data(spec['history'][2])
            assert indices[0]==(0,0)
            second,third=indices[1:4],indices[4:]
            assert len(second)==len(third)==3
            def turn(a,b,c):
                return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
            def inside(points,p):
                for x,y,z in combinations(points,3):
                    d=turn(x,y,z)
                    if d and min(d*turn(x,y,p),d*turn(y,z,p),d*turn(z,x,p))>=0:return True
                return False
            @lru_cache(None)
            def possible(name,u,v):
                a,b,c,d,e,f,g=matrices[name]
                res=set()
                for w in third:
                    pts=((0,0),u,v,w)
                    assert all(min(x,y)>=-1 for x,y in pts)
                    if all(inside(pts,(Q(a*x+b*y+c,g),Q(d*x+e*y+f,g)))for x,y in pts):res.add(w)
                return res
            for t in spec['opening']:
                update=fullmatch(r'The second possible update is (Birch|Elm)\.',t)[1]
                good=[]
                for k,text in menu.items():
                    u,=data(text)
                    assert all(any(possible(h,u,v)for v in second)for h in ('Ash',update))
                    shared=[v for v in second if possible('Ash',u,v) and possible(update,u,v)]
                    assert all(not possible('Ash',u,v)&possible(update,u,v) for v in shared)
                    if shared:good.append(k)
                winner(good)
        elif tag=='restrictedtype':
            # Exhaust both families of subset tests on each extremal rank-one matrix.
            profiles={}
            for k,text in menu.items():
                u,v=[tuple(map(int,t.split(',')))for t in findall(r'\(([0-9,]+)\)',text)]
                assert len(u)==len(v)==6 and all(x<=y<=4*x for x,y in zip(u,v))
                profiles[k]=u,v
            for line in spec['opening']:
                h=int(fullmatch(r'The conclusion will be needed for h = ([14])\.',line)[1])
                root={1:1,4:2}[h]
                good=[]
                for k,(u,v) in profiles.items():
                    w=tuple(Q(a,root)for a in (u if h==1 else v))
                    delta=[a-b for a,b in zip(w,(0,)+w)]
                    assert delta==sorted(delta,reverse=True) and min(delta)>=0
                    bound=sum(a/i for i,a in enumerate(delta,1))
                    assert sum(a/i for i,a in enumerate(delta[:4],1))<=22
                    M=[[a/root if j<h else Q(0) for a in delta] for j in range(6)]
                    for m in range(1,7):
                        for E in combinations(range(6),m):
                            y=sorted((sum(r[i]for i in E)for r in M),reverse=True)
                            assert y[0]<=u[m-1] and sum(y[:4])<=v[m-1]
                    y=sorted([sum(a/i for i,a in enumerate(r,1))for r in M],reverse=True)
                    assert sum(y[:h])/root==bound
                    if bound<=22:good.append(k)
                winner(good)
        else:raise ValueError(tag)
        assert len(found)==2 and found[0]!=found[1]
        return ''.join(found)
    return check(spec)


def r52_papere(spec):
    def check(spec):
        from itertools import product,combinations,permutations
        from collections import Counter
        from math import gcd,comb
        from fractions import Fraction as Q
        from re import fullmatch,findall
        tag=spec['name']
        menu=spec['options']
        found=[]
        def winner(ok):
            one,=ok
            found.append(one)
        if tag=='celllemmas':
            def pairs(s):return [tuple(map(int,a))for a in findall(r'\((\d+),(\d+)\)',s)]
            total,den=map(int,findall(r'\d+',spec['problem']))
            assert den==16 and spec['history'][1].count('D³')==3
            for op in spec['opening']:
                pri=pairs(op)+pairs(spec['history'][1])
                assert len(pri)==3
                good=[]
                for k,v in menu.items():
                    (p,q),=pairs(v)
                    assert p+q==total
                    # Compare both two-generation costs exactly at D=4^den.
                    # If the bound fails here, verify that a return coefficient
                    # is at least one at every D, not just at this sample.
                    costs=[Q(4)**(den*3-i*p-j*q)for i,j in pri]
                    A,B,C=costs
                    assert max(costs)>=1
                    if A*(B+C)<1:
                        K=(1+2*A)/(1-A*(B+C))
                        assert 1+A*((1+B*K)+(1+C*K))==K and K>=1
                        good.append(k)
                    else:
                        assert A*max(B,C)>=1
                        assert any((i+pri[0][0])*p+(j+pri[0][1])*q<=6*den for i,j in pri[1:])
                winner(good)
        elif tag=='meshlemma':
            assert 'n^s/k^6 + k^6/n^(s+1)' in spec['history'][1]
            assert 'k^a/n^3 + 1/k^b' in spec['history'][2]
            # Discrete Green kernel. On each half it is affine and the slope jump at n/2 is -2.
            for n in (2,4,6,8,22):
                w=tuple(min(i,n-i)for i in range(n+1))
                assert [w[i-1]-2*w[i]+w[i+1]for i in range(1,n)]==[-2*(i==n//2)for i in range(1,n)]
                assert sum(t*t for t in w)*12==n**3+2*n
            for op in spec['opening']:
                s={'two':2,'three':3}[fullmatch(r'The approximation index s equals (two|three)\.',op)[1]]
                good=[]
                for key,v in menu.items():
                    a,b=map(int,findall(r'\d+',v))
                    # All residual powers u*t+v are strictly negative. Check the intervals between roots.
                    terms=[(-6,s),(6,-s-1),(2*a,-3),(-2*b,3)]
                    points=sorted({Q(0)}|{Q(-c,d)for d,c in terms})
                    if any(all(d*(x+y)+2*c<0 for d,c in terms)for x,y in zip(points,points[1:])):good.append(key)
                winner(good)
        elif tag=='hornlift':
            def pairs(s):return [tuple(map(int,w))for w in findall(r'\((\d+),(\d+)\)',s)]
            w,=pairs(spec['history'][2])
            assert len({w}|{a for v in menu.values()for a in pairs(v)})==7
            for op in spec['opening']:
                m,n=fullmatch(r'The substitution M sends \(u,v\) to \(2u\+(\d*)v,u\+(\d*)v\)\.',op).groups()
                m,n=int(m or 1),int(n or 1)
                assert 2*n-m==1
                good=[]
                for key,v in menu.items():
                    S=[w]+pairs(v)
                    assert len(S)==3
                    imgs=[(2*i+m*j,i+n*j)for i,j in S]
                    def det(u,v):return u[0]*v[1]-v[0]*u[1]
                    assert all(min(det(x,y)for x in S)<=0<=max(det(x,y)for x in S)for y in imgs)
                    # Exact additive closure up to a coordinatewise bound on all three requested images.
                    a,b=map(max,zip(*imgs));ok={(0,0)}
                    for i in range(a+1):
                        for j in range(b+1):
                            if any((i-u,j-v)in ok for u,v in S):ok.add((i,j))
                    assert imgs[0] in ok
                    if set(imgs)<=ok:good.append(key)
                winner(good)
        else:raise ValueError(tag)
        assert len(found)==2 and found[0]!=found[1]
        return ''.join(found)
    return check(spec)


def r52_paperf(spec):
    def check(spec):
        from functools import lru_cache
        from fractions import Fraction as Q
        from itertools import combinations,permutations,product
        from re import findall,fullmatch
        tag=spec['name']
        menu=spec['options']
        found=[]
        def winner(ok):
            one,=ok
            found.append(one)
        if tag=='squarepath':
            hist=spec['history'][0]
            initial=tuple(map(int,findall(r'\d+',hist.split('Start at (')[1].split(')')[0])))
            fixed=tuple(map(int,findall(r'\d+',hist.split('lower form lists ')[1])))
            centre=fixed[-1]
            assert fixed[-2]==centre and len(fixed)==7 and 'at most four' in spec['history'][2]
            @lru_cache(None)
            def reverse(state,left):
                # Construct predecessors from two equal entries. No forward layer counts.
                if left==0:return frozenset([state])
                bag={state}
                for v in set(state):
                    if state.count(v)<2:continue
                    t=list(state);t.remove(v);t.remove(v)
                    for j in range(1,1+min(v-min(initial),max(initial)-v)):
                        bag.update(reverse(tuple(sorted(t+[v-j,v+j])),left-1))
                return frozenset(bag)
            for op in spec['opening']:
                rad={'three':3,'four':4}[fullmatch(r'Use radius (three|four) in the lower form\.',op)[1]]
                end=tuple(sorted(fixed[:-2]+(centre-rad,centre+rad)))
                good=[]
                for k,v in menu.items():
                    i,j=map(int,findall(r'U_(\d+)',v))
                    assert i!=j and not (i+j)%2
                    p=list(initial);p.remove(i);p.remove(j)
                    nxt=tuple(sorted(p+[(i+j)//2]*2))
                    assert sum(nxt)==sum(end) and all(sum(nxt[:d])<=sum(end[:d])for d in range(7))
                    if nxt in reverse(end,3):good.append(k)
                winner(good)
        elif tag=='linetrail':
            p=5
            def points(v):return {(int(i),int(j)) for i,j in findall(r'\((\d+),(\d+)\)',v)}
            U,G=map(points,spec['history'][0].split('The three other targets are'))
            assert len(U)==7 and len(G)==3
            # Generate lines from pairs, including all vertical directions automatically.
            def line(x,y):return frozenset(tuple((a+t*(b-a))%p for a,b in zip(x,y))for t in range(p))
            @lru_cache(None)
            def nextsteps(S):
                ls={line(x,y)for x,y in combinations(sorted(S),2)}
                return [S|L for L in ls if 3<=len(S&L)<5]
            @lru_cache(None)
            def can(S,F,k):
                if F<=S:return True
                if k==0 or len(F-S)>2*k:return False
                return any(can(T,F,k-1)for T in nextsteps(S))
            for op in spec['opening']:
                targets=frozenset(G|points(op))
                assert len(targets)==4 and not U&targets
                good=[]
                for c,v in menu.items():
                    f=fullmatch(r'Use y=(?:(\d)x(?:\+(\d))?|0)\.',v)
                    a,b=map(int,[f[1]or 0,f[2]or 0])
                    L={(i,(a*i+b)%p)for i in range(p)}
                    assert len(U&L)==3 and not L&targets
                    s=frozenset(U|L)
                    assert all(can(s,targets-{x},3)for x in targets)
                    if can(s,targets,3):good.append(c)
                winner(good)
        elif tag=='idealpath':
            a,b,c,d=[tuple(map(int,u)) for u in findall(r'M\((\d{3})\)',spec['history'][0])]
            assert (a,b,c,d)==((2,2,2),(4,1,2),(1,1,1),(4,1,1))
            assert ' - 2T.' in spec['history'][0] and 'six' in spec['history'][2]
            def norm(terms):
                from collections import Counter
                total=Counter()
                for p,s in terms:total[p]+=s
                return tuple(sorted((p,s)for p,s in total.items() if s))
            def edge(t,p,i):
                assert p[i]>1
                return norm([((tuple(n-(k==i) for k,n in enumerate(q)) if q==p else q),v)for q,v in t])
            @lru_cache(None)
            def cost(t,left):
                if not t:return 0
                if not left:return 10
                return 1+min((cost(edge(t,q,i),left-1) for q,_ in t for i,h in enumerate(q) if h>1),default=10)
            for op in spec['opening']:
                xy=tuple(map(int,findall(r'\d+',op)))
                assert len(xy)==3
                start=norm(zip([a,b,c,d,xy],[1,-1,1,1,-2]))
                viable=[]
                for k,v in menu.items():
                    i='xyz'.index(fullmatch(r'Use the generator in ([xyz])\.',v)[1])
                    t=edge(start,a,i)
                    assert len(t)==5
                    n=cost(t,6)
                    assert n<=6
                    if n<6:viable.append(k)
                winner(viable)
        else:raise ValueError(tag)
        assert len(found)==2 and found[0]!=found[1]
        return ''.join(found)
    return check(spec)


def r52_paperg(spec):
    def check(spec):
        from functools import lru_cache
        from fractions import Fraction as Q
        from itertools import combinations,permutations,product
        from re import findall,fullmatch
        tag=spec['name']
        menu=spec['options']
        found=[]
        def winner(ok):
            one,=ok
            found.append(one)
        if tag=='invariantchain':
            def points(s):
                return tuple((int(a),int(b))for a,b in findall(r'\((-?\d+),(-?\d+)\)',s.replace('−','-')))
            zero,goal=(0,0),(6,0)
            assert points(spec['history'][0])==((0,4),goal,zero)
            lib=points(spec['history'][3])
            assert len(set(lib))==6 and 'At most two' in spec['history'][3]
            for op in spec['opening']:
                t=int(findall(r't=(\d+)',op)[0])
                def valid(p,S):
                    # Strict separation test by supporting lines between pairs of known rows.
                    a,b=p
                    target=(-3*b,4*a+t*b)
                    def side(q,r,x):
                        return (r[0]-q[0])*(x[1]-6*q[1])-(r[1]-q[1])*(x[0]-6*q[0])
                    for q,r in permutations(S,2):
                        if side(q,r,target)>=0:continue
                        if all(side(q,r,(6*i,6*j))>=0 for i,j in S):return False
                    return True
                def finish(p,S,d):
                    if valid(p,S):return True
                    return d>0 and any(valid(p,S+(v,)) and finish(v,S+(v,),d-1)for v in lib if v not in S)
                good=[]
                for c,text in menu.items():
                    p,=points(text)
                    S=(zero,goal,p)
                    assert p[1]!=0 and min(20+i+j for i,j in S+lib)>0 and valid(goal,S)
                    assert sum(valid(p,S+(x,)) for x in lib)>1
                    assert not finish(p,S,1)
                    if finish(p,S,2):good.append(c)
                winner(good)
        else:raise ValueError(tag)
        assert len(found)==2 and found[0]!=found[1]
        return ''.join(found)
    return check(spec)


def r53_aops(spec):
    # Independent checks from the visible alternatives and opening alone.
    def check(a):
        from fractions import Fraction as F
        from itertools import product
        from math import isqrt
        import re

        def nums(s):
            return tuple(map(int,re.findall('[0-9]+',s)))

        def moment(sentence,labels):
            m=F(*nums(sentence))
            assert m in (8,F(1,8))
            out=[]
            for j,s in enumerate(labels):
                h=F(*nums(s))
                S=2*h+1/(1+m)
                # Complement when m=1/8. Then S'=1 forces a+b+c=6
                # at product eight, hence equality in arithmetic-geometric mean.
                V=S if m==8 else 3-S
                assert V>=1
                def M(S,P):
                    T=(1+m)*P+S-1
                    return S**3-3*S*T+3*P-3*h*(S**2-2*T)+3*h*h*S-3*h**3
                assert M(S,0)==M(S,1)
                assert M(S+1,1)-M(S+1,0)==-3*(1+m)
                if V==1:
                    w=F(1,3) if m==8 else F(2,3)
                    assert 3*w==S and (1-w)**3==m*w**3
                    assert M(S,w**3)==3*(w-h)**3
                    out.append(j)
                    continue
                collisions=[]
                for p in (F(1,4),F(1,3)):
                    t=V-p
                    q=(1-p)*(1-V+p)/(9*p-1)  # product of the two other roots
                    if m!=8:
                        p,t,q=1-p,2-t,1-t+q
                    assert 0<t<2 and 0<4*q<t*t and 1-t+q>0 and 0<p<1
                    assert p+t==S and (1-p)*(1-t+q)==m*p*q
                    value=(p-h)**3+(t-2*h)**3-3*(t-2*h)*(q-h*t+h*h)
                    assert M(S,p*q)==value
                    collisions.append((p*q,value))
                assert collisions[0][0]!=collisions[1][0] and collisions[0][1]==collisions[1][1]
            return out

        def ratio(sentence,labels):
            p,=nums(sentence)
            assert p in (12,15)
            J=lambda q:p*p*q*q-4*q**3-4*p**3-27+18*p*q
            D=lambda q:F(2*(p*p-2*q-3)*(p*q-1)**2,p*(p+q+2)**3)
            # Verify the derivative numerator identity exactly for the degree <=2 polynomial.
            for q in (0,1,2):
                b=p*p-3-2*q
                c=p+q+2
                u=p*q-1
                assert -2*u*c+2*p*b*c-3*b*u==(p+1)**2*(2*p*p-5-(p+4)*q)
            # The discriminant has a single maximum on q>0. Its positive
            # superlevel is one interval, and q>=3 throughout for positive roots.
            left=F(7) if p==12 else F(77,10)
            peak=F(2*p*p-5,p+4)
            assert 3<left<peak and min(J(left),J(peak))>0
            lo,hi=(F(3),F(40)) if p==12 else (F(15,2),F(60))
            assert lo<left<peak<hi and J(lo)<0 and J(hi)<0
            out=[]
            for j,s in enumerate(labels):
                k,=nums(s)
                if k>=D(peak) or k<=min(D(lo),D(hi)):
                    out.append(j)
                else:
                    # The derivative must change sign inside a genuine open
                    # interval of feasible cubic data, precluding injectivity.
                    assert D(left)<k<D(peak)
            return out

        def minimum(sentence,labels):
            M=F(*nums(sentence))
            fp=lambda x:F(x-2,x**3)
            fpp=lambda x:F(6-2*x,x**4)
            assert M>6 and fp(-6)==fp(3)==F(1,27)
            # A stationary point with interior negatives exists before either floor.
            diff=lambda t:fp(-t)-fp((7+2*t)/5)
            assert diff(F(6))>0>diff(F(13,2)) and M>=F(13,2)
            x=F(7,3)
            assert -7+6*x==7 and fp(x)==fp(-7) and min(fpp(x),fpp(-7))>0
            if M>7:
                term='strict local minimum'
            else:
                # Every negative is -s with 6<=s<M. The increasing positive
                # branch forces both positive cubic roots above x. Vieta bounds
                # them by M-x. At most one may exceed 3 at a local minimum.
                assert fp(-M)>fp(-7) and x<3
                for k in range(1,7):
                    lower=7+6*k
                    upper=7+M*k
                    count=7-k
                    assert upper<=count*x or lower>=(count-1)*3+(M-x)
                term='at stationary tuples but never'
            return [j for j,s in enumerate(labels) if term in s]

        def field(sentence,labels):
            P,=nums(sentence)
            R=2*(186-11**2)
            tw=2*(8*P-6*11**4-5*11**2*R)
            assert 0<2*tw<R*R
            def root(n):
                z=isqrt(n)
                assert z*z==n
                return z
            # t+w and t-w determine all real branches, including simultaneous
            # sign changes. Test the quartic on each reconstruction directly.
            plus,minus=root(R*R+2*tw),root(R*R-2*tw)
            def sq(n):return n>=0 and isqrt(n)**2==n
            def mul(a,b,n):return a[0]*b[0]+n*a[1]*b[1],a[0]*b[1]+a[1]*b[0]
            good=set()
            rejected=[]
            for u,v in product((plus,-plus),(minus,-minus)):
                assert (u+v)%2==0
                t,w=(u+v)//2,(u-v)//2
                assert t*w==tw and t*t+w*w==R*R
                X,Y=(R+t)//2,(R-t)//2
                assert X+Y==R and X-Y==t and 4*X*Y==w*w
                n=next(d for d in range(1,X+1)if X%d==0 and sq(X//d))
                x,y=root(X//n),root(Y//n)*(1 if w>0 else -1)
                assert n*x*x==X and n*y*y==Y and 2*n*x*y==w
                # Coordinates are doubled. Hence the quartic and square sum
                # have factors 16 and 4, respectively.
                A=[(11,x),(11,y),(11,-x),(11,-y)]
                squares=[mul(z,z,n)for z in A]
                assert tuple(map(sum,zip(*squares)))==(4*186,0)
                terms=[mul(mul(A[i],A[(i+1)%4],n),(4*186-squares[i-1][0],-squares[i-1][1]),n)for i in range(4)]
                assert tuple(map(sum,zip(*terms)))==(16*P,0)
                if max(X,Y)>=121:
                    rejected.append((max(X,Y),n))
                    continue
                for j,s in enumerate(labels):
                    d,=nums(s)
                    if all(sq(z) or sq(z*d)for z in (X,Y)):good.add(j)
            assert len(rejected)==2 and all(z==121 and n==1 or z>121 and n==5 for z,n in rejected)
            return sorted(good)

        labels=list(a['options'].values())
        prefix=labels[0].split()[0]
        decide=locals()[{'Center':'moment','Subtract':'ratio','Interior':'minimum','Use':'field'}[prefix]]
        picks=[]
        for sentence in a['opening']:
            winners=decide(sentence,labels)
            assert len(winners)==1
            picks.append(list(a['options'])[winners[0]])
        assert len(set(picks))==2
        return ''.join(picks)
    return check(spec)


def r53_aopsb(spec):
    # Recompute from visible premises and options. No label or source lookup.
    def check(a):
        from fractions import Fraction as F
        from itertools import combinations,product
        from math import isqrt
        import re

        def nums(s):
            return tuple(map(int,re.findall('-?[0-9]+',s.replace('−','-'))))

        def pivots(p,labels):
            h,=nums(p)
            one=(1,1,1)
            axes=((1,0,0),(0,1,0),(0,0,1),one)
            def dot(a,b):return sum(x*y for x,y in zip(a,b))
            def cross(a,b):return [a[j]*b[k]-a[k]*b[j]for j,k in ((1,2),(2,0),(0,1))]
            m=(1,h,-1)
            bad=set()
            for i,j in combinations(range(4),2):
                # The kernel belongs to the plane generated by the pivot pair
                # precisely when its dot product with the normal n is zero.
                n=cross(axes[i],axes[j])
                det=dot(one,cross(m,n))
                assert det
                for e in (-1,1):
                    y=F(h,3)+F(e,2)
                    v=tuple((x+y*z+F(sum(n),2)*w)/det for x,z,w in
                            zip(cross(m,n),cross(n,one),cross(one,m)))
                    assert sum(v)==1 and dot(m,v)==y and 2*dot(n,v)==sum(n)
                    T=F(1,2)-dot(v,v)
                    if T<=0 or min(v)<=0:continue
                    def gram(a,b):return dot(a,v)*dot(b,v)+T*(dot(a,b)-sum(a)*sum(b))
                    def minor(a,b):return gram(a,a)*gram(b,b)-gram(a,b)**2
                    assert minor(axes[i],axes[j])==0
                    assert all(gram(a,a)>0 and any(minor(a,b)>0 for b in axes)for a in axes[:3])
                    bad.add((i,j))
            assert len(bad)==5
            options=['XYZ'.index(s[-2]) for s in labels]
            return [j for j,i in enumerate(options) if any(i in pair and pair not in bad
                                                         for pair in combinations(range(4),2))]

        def induct(p,labels):
            L=F(*nums(p))/2
            out=[]
            for j,s in enumerate(labels):
                h=F(*nums(s))
                assert 0<h<=2
                good=True
                for a0 in (L,3*L):
                    b=6/a0
                    assert a0*b-2==4 and 2*a0-1>=1 and 10-b>=2
                    # The fractional ratio update is increasing by determinant one.
                    assert (-5)+a0*b==1
                    w,z=a0*h-1,5*h-b
                    assert w>0 and z>0
                    defect=(a0*h)**2-6*a0*h+6
                    assert a0*(z-h*w)==-defect
                    good &= z>=h*w
                # The defect is convex in a. Both endpoints are necessary and sufficient.
                if good:out.append(j)
            return out

        def feet(p,labels):
            t=F(*nums(p))
            v,w=F(3,8),F(5,9)
            k=(1-2*t)**2
            alpha=(w-v)**2
            beta=alpha-k*(w-v)
            gamma=k*v*(1-w)
            delta=beta*beta-4*alpha*gamma
            root=F(isqrt(delta.numerator),isqrt(delta.denominator))
            assert root>0 and root*root==delta
            good=[]
            ratios=[]
            for u in ((beta-root)/(2*alpha),(beta+root)/(2*alpha)):
                assert 0<u<1
                H=v*(1-u)+w*u
                X,Y=v*(1-u)/H,w*u/H
                S=(Y-u)/(1-2*t)
                assert min(X,Y)>0 and X+Y==1 and S<0
                assert S*S+X*Y==u*(1-u)/H
                # Coordinates in the basis of the two perpendicular radius vectors OA and OD.
                A,B,C,D=(1,0),(0,S/Y),(S/X,0),(0,1)
                def sub(a,b):return tuple(i-j for i,j in zip(a,b))
                def dot(a,b):return X*a[0]*b[0]+Y*a[1]*b[1]
                def lerp(a,b,t):return tuple(i+t*(j-i)for i,j in zip(a,b))
                E,W,G=lerp(B,A,t),lerp(B,C,t),lerp(D,C,t)
                assert E[1]==W[1] and W[0]==G[0]
                for point,l,r,h in ((E,D,C,v),(W,D,A,u),(G,A,B,w)):
                    assert dot(sub(point,lerp(l,r,h)),sub(r,l))==0
                side=dot(sub(B,C),sub(B,C))
                assert side+1==H/(v*w)
                ratios.append(side)
                if side>1:good.extend(j for j,s in enumerate(labels) if F(*nums(s))==u)
            assert min(ratios)<=1<max(ratios)
            return good

        def sharp(p,labels):
            M=F(*nums(p))
            ks=[F(*nums(s)) for s in labels]
            assert all(0<k<1 for k in ks)
            # For A=max(a,b,c)>1 and X=A^2 the determinant giving the
            # derivative in U is X(X-3)-(1/X-3)=(X-1)^3/X>0.
            # On b=c=1/r and a=r^2 the constraint is 2r+1/r^2, increasing.
            # The reduced ratio decreases since the derivative numerator
            # in A is -2(A^2+A+1). Verify all identities as polynomials.
            for X in range(1,5):
                assert X*X*(X-3)-(1-3*X)==(X-1)**3
                assert 2*X*(X+2)-(2*X+1)*(2*X+2)==-2*(X*X+X+1)
            for A in range(1,7):
                assert (1+2*A**3-3*A**2)*(A+2)==(A**3+2-3*A)*(2*A+1)
            # Each specified constraint has an integer boundary r. It must
            # divide the constant of 2*den*r^3-num*r^2+den=0.
            roots=[r for r in range(2,M.denominator+1) if 2*r+F(1,r*r)==M]
            assert len(roots)==1
            r,=roots
            a,b,c=F(r*r),F(1,r),F(1,r)
            assert a*b*c==1 and a*b+b*c+c*a==M
            x,y,z=a*a,b*b,c*c
            t,s=x+y+z,x*y+y*z+z*x
            D=(2*x+7)*(2*y+7)*(2*z+7)
            G=F(1,3)-sum(1/(2*u+7) for u in (x,y,z))
            bound=(s-3)/(t-3)
            assert bound==(2*a+1)/(a*(a+2)) and 3*D*G==2*(7*t+8*s-45)
            for k in ks:
                assert (3*D*G>=2*(7+8*k)*(t-3))==(k<=bound)
            return [j for j,k in enumerate(ks)if k==bound]

        labels=list(a['options'].values())
        route={'Pivot':'pivots','Maintain':'induct','Realize':'feet','Claim':'sharp'}
        solve=locals()[route[labels[0].split()[0]]]
        answer=[]
        for premise in a['opening']:
            picked=solve(premise,labels)
            assert len(picked)==1
            answer.append(list(a['options'])[picked[0]])
        assert len(set(answer))==2
        return ''.join(answer)
    return check(spec)


def r53_aopsc(spec):
    # Recompute only from the displayed condition and proposed actions.
    def check(a):
        from fractions import Fraction as F
        from math import isqrt
        from itertools import combinations,product
        import re
        def nums(s):
            return tuple(map(int,re.findall('[0-9]+',s)))

        def smooth(p,labels):
            L=F(*nums(p))
            ell,u=4*L/5,8*L/5
            def phi(V,W):return V**2-2*L*W+8*L**2*V/5
            # Verify the expansion of the source gap by a grid for a cubic
            # in q and an affine function of r.
            for q,r in product(map(F,range(4)),map(F,range(2))):
                G=2*(9-2*q)**3-243+81*q-54*r
                V=4*(3-q)/3
                assert 4*L*G/27-L*V**3-(6*L-1)*V**2-(9*L-8*L**2/5)*V==phi(V,4*(r-q+2))
            def post(d):return phi(d*d,d**3)
            # The decrease polynomial has degree four. Check its factorization.
            for d in map(F,range(-2,3)):
                assert post(d)-post(-d/2)==F(15,16)*d*d*(d-ell)*(d-u)
            Z=F(15,32)*F(9,32)
            assert phi(F(3,4)-4*Z/3,3*Z)>max(post(F(-1,2)),post(F(3,4)))
            ranges={'a':(F(-1,2),F(-15,32)),'b':(F(-9,32),F(-1,4)),'c':(F(3,4),F(3,4))}
            out=[]
            for j,s in enumerate(labels):
                i,=set(ranges)-set(re.findall(r'\b[abc]\b',s))
                lo,hi=ranges[i]
                for step in range(20):
                    if lo>ell and hi<u:
                        assert post(lo)<post(-lo/2)
                        break
                    assert hi<=ell or lo>=u
                    if max(abs(lo),abs(hi))<=ell:
                        out.append(j)
                        break
                    lo,hi=-hi/2,-lo/2
                else:raise AssertionError('undecided descent')
            return out

        def center(p,labels):
            L,=nums(p)
            # Nonempty acute scalene examples with BC=1.
            sides=sorted([F(1),F(L,2)-F(1,10),F(L,2)+F(1,10)])
            assert len(set(sides))==3 and sides[2]**2<sides[0]**2+sides[1]**2
            k=L*L
            upper=1+F(k-1,1+3*L)
            out=[]
            for j,s in enumerate(labels):
                r=1/F(*nums(s))
                def encoded(x):
                    t=(x-1)/(k-1)
                    n=(1-t)/x
                    assert 0<t<n<1 and 1-t>3*L*t
                    assert k*t*n==(1-t)*(1-n)
                    return (r*t+n)/(1+r)
                # For z=k/r there is a collision precisely if we can choose
                # x != z/x both inside (1,upper). Derive and test witnesses.
                z=F(k,r)
                lo,hi=max(F(1),z/upper),min(upper,z)
                if lo<hi:
                    x=(2*lo+hi)/3
                    if x*x==z:x=(lo+2*hi)/3
                    assert x*x!=z and encoded(x)==encoded(z/x)
                else:
                    x,y=(1+upper)/2,(2+upper)/3
                    assert encoded(x)!=encoded(y)
                    assert (encoded(x)-encoded(y))*(1+r)==(x-y)/(k-1)*(r-F(k,x*y))
                    out.append(j)
            return out

        def circles(p,labels):
            t=F(*nums(p))
            z=F(1,7)
            points=[z,F(1,5),F(1,3),F(5,11),F(1)]
            def cubic(w):return t*w**3-w*w-z*z*w+t*z*z
            def side2(w):return (1+49*w)/(1+w)
            intervals=[]
            # Two sign brackets give both positive roots by Descartes.
            # The ray condition is t>0. In the open acute range both feet
            # are strictly inside because AE=AF=7(1-w)/2.
            assert t>0 and F(7,2)*(1-z)==3
            assert side2(points[1])==9 and side2(points[3])==16
            for w in points:
                U,V=1/(1+w),w/(1+w)
                P,Q=U-t*V,t*U-V
                radius=49*P*P/U+Q*Q/V
                first=radius-49*P/U+Q/V
                second=radius-49*(U-V)*P/(U*U)
                # Direct substitution. Both residuals vanish at cubic roots.
                assert first==(t+1)*49*cubic(w)/(w*(1+w))
                assert second==first-49*cubic(w)/w
                assert cubic(w)!=0
            for x,y in zip(points,points[1:]):
                if cubic(x)*cubic(y)<0:intervals.append((x,y))
            assert len(intervals)==2
            order={'3':F(9),'4':F(16)}
            for k,(x,y)in zip('xy',intervals):
                assert z<=x<y<=1
                order[k]=side2((x+y)/2)
            assert len(set(order.values()))==4
            return [j for j,s in enumerate(labels)if re.findall('[34xy]',s)==sorted(order,key=order.get)]

        def disks(p,labels):
            w=F(*nums(p))
            e=F(1,8)
            # For e<=E<1/4 the gap E-E^2 is increasing, so x>=1/2 implies
            # x is at most the larger root of x(1-x)=w+e-e^2.
            disc=1-4*(w+e-e*e)
            d=F(isqrt(disc.numerator),isqrt(disc.denominator))
            assert d*d==disc
            x=(1+d)/2
            h=x*(1-x)-e  # height squared
            assert F(1,2)<x<1 and h>0
            c,b=x*x+h,(1-x)**2+h
            assert c+b==F(3,4) and c*b==w
            R=c/(2*x)
            r=b/(2*(1-x))
            assert 0<r<R<F(1,2) and R==(1-e/x)/2
            # Check the covering directly on all vertices of the five
            # triangles. Vertical components are in units of the altitude.
            A,B,C=(x,1),(0,0),(1,0)
            U,V=(R,0),(1-r,0)
            G,J=(x/2,F(1,2)),((x+1)/2,F(1,2))
            def norm(P,Q):return (P[0]-Q[0])**2+h*(P[1]-Q[1])**2
            for ctr,tri in ((B,(B,U,G)),(A,(G,U,A)),(A,(A,U,V)),(A,(A,V,J)),(C,(C,V,J))):
                assert all(norm(ctr,t)<=R*R for t in tri)
            assert min(norm(Z,U)for Z in (A,B,C))==R*R
            return [j for j,s in enumerate(labels)if F(*nums(s))==R]

        labels=list(a['options'].values())
        route={'Average':'smooth','Set':'center','Take':'circles','Bound':'disks'}
        solve=locals()[route[labels[0].split()[0]]]
        answer=[]
        for premise in a['opening']:
            picked=solve(premise,labels)
            assert len(picked)==1
            answer.append(list(a['options'])[picked[0]])
        assert len(set(answer))==2
        return ''.join(answer)
    return check(spec)


def r53_aopsd(spec):
    # Each checker receives only a premise and visible alternatives.
    def check(a):
        from fractions import Fraction as F
        from itertools import product,combinations,permutations
        from math import gcd,isqrt
        import re

        def nums(s):
            return tuple(map(int,re.findall('[0-9]+',s)))

        def exchange(p,labels):
            ends=nums(p)
            cases=[(ends[0],)+v+(ends[1],) for v in permutations(sorted(set(range(1,8))-set(ends)))]
            def cuts(x,j):
                s,t=x.index(1),x.index(j)
                out=set()
                for d in (-1,1):
                    if not(0<=s+d<len(x) and 0<=t+d<len(x)):continue
                    if x[s+d]<=j:continue
                    l,r=sorted((s,t))
                    if d==1:l,r=l+1,r+1
                    z=x[:l]+x[l:r][::-1]+x[r:]
                    assert (z[0],z[-1])==ends and abs(z.index(1)-z.index(j))==1
                    out.add(d)
                return out
            out=[]
            for k,s in enumerate(labels):
                i,j=nums(s)
                assert i==1 and 2<j<=6
                # Uniform positive argument for all n. Both neighbors of 1
                # cannot be endpoints, and at most one may be below j unless
                # two distinct smaller values including an interior one exist.
                small=set(range(2,j))
                guaranteed=j not in ends and (len(small)<2 or small<=set(ends))
                # Check sharpness on seven vertices. For a losing target this
                # gives an actual path without either admissible exchange.
                moves=[cuts(x,j) for x in cases if abs(x.index(1)-x.index(j))!=1]
                assert any(moves) and all(moves)==guaranteed
                if guaranteed:
                    assert {1} in moves and {-1} in moves
                    out.append(k)
            return out

        def parity(p,labels):
            n,=nums(p)
            # The squarefree parts are literal integers. On heights 1 and 2
            # their extra layers are exactly F_2 and F_3.
            Fm=[2**(2**j)+1 for j in range(4)]
            assert all(gcd(x,y)==1 for x,y in combinations(Fm,2))
            assert Fm[0]*Fm[1]==15 and Fm[2]*Fm[3]*15==65535
            out=[]
            for j,s in enumerate(labels):
                a0,a1,k=nums(s)
                assert (a0,a1)==(0,1) and k<n
                bad=[]
                # Every kernel vector is specified by its first k bits.
                for seed in product((0,1),repeat=k):
                    if not any(seed):continue
                    x=list(seed)
                    for i in range(n):x.append(x[i]^x[i+1])
                    if x[n:]!=x[:k]:continue
                    seq=[(15,65535)[i] for i in x[:n]]
                    assert any(t!=15 for t in seq)
                    for i in range(n):
                        m=seq[i]*seq[(i+1)%n]*seq[(i+k)%n]
                        assert m%15==0 and isqrt(m//15)**2==m//15
                    bad.append(seed)
                if not bad:out.append(j)
            return out

        def asymptotic(p,labels):
            t=F(*nums(p))
            assert 0<t<1
            def expansion(a):
                # For a=c^t or b=c^t in the appropriate slot, use the
                # variable's leading power of c. Record first-order terms
                # with bounded remainders from (1+x)^(1/3).
                terms={}
                tails=[]
                for base,inc,sign,coefficient in (
                        (0,1+a,1,1),(a,1-a,1,1),(F(a+2,3),1-a,1,1),(0,1+a,-1,9)):
                    power=base+inc
                    terms[power]=terms.get(power,0)+F(sign*coefficient,3)
                    tails.append(base+2*inc)
                # The first two linear contributions add exactly to
                # (1-c)c/3. Keep them together before comparing orders.
                terms[F(1)]-=F(1,3)
                terms[1+a]-=F(1,3)
                assert terms[1]==0
                tails.append(F(2))
                d=min(k for k,v in terms.items()if v)
                assert d<min(tails)
                return d,terms[d]
            order,limit=expansion(t)
            assert limit!=0 and expansion(F(2,5))[0]==F(7,5)
            return [i for i,s in enumerate(labels)if F(*nums(s))==order]

        def filterpair(p,labels):
            b,=nums(p)
            assert b>1
            out=[]
            for j,s in enumerate(labels):
                lam=F(*nums(s))
                assert lam>5
                h=lam*(b-1)/(b+1)
                # An ambiguous sign and role swap needs two distinct roots
                # of X^2-hX+4 inside (1,4), one on each side of two.
                g=lambda x:x*x-h*x+4
                if g(1)>0 and g(2)<0 and g(4)>0:
                    # Reduce the two coefficient identities modulo that
                    # polynomial, independently of the numerical square roots.
                    for x in (-1,0,1):
                        H=lambda z:z*z+lam*z+4
                        assert H(x)+b*H(-x)==(b+1)*g(x)
                    assert h*h>16
                else:
                    assert h<=4 or h>=5
                    if h==4:assert g(2)==0 and h*h==16
                    if h==5:assert g(1)==g(4)==0
                    out.append(j)
            return out

        def spacing(p,labels):
            m,=nums(p)
            assert m>32
            out=[]
            for j,s in enumerate(labels):
                h,=nums(s)
                i=17-h
                assert (m-4*i)%3==0
                k=(m-4*i)//3
                assert 0<k<17 and i+k>17
                # The two short gaps cannot contain an intermediate mark.
                # Check a realizing step from their two congruences.
                witnesses=[]
                for step in range(1,m):
                    if gcd(step,m)!=1 or step*i%m!=3 or step*k%m!=m-4:continue
                    z=sorted(step*t%m for t in range(17))
                    gaps=[b-a for a,b in zip(z,z[1:]+[m])]
                    if set(gaps)=={3,4,7} and (gaps[0],gaps[-1])==(3,4):
                        assert gaps.count(3)==h and gaps.count(4)==17-k
                        witnesses.append(step)
                assert bool(witnesses)==(gcd(i,k)==1)
                if witnesses:out.append(j)
            return out

        def extend(p,labels):
            q,=nums(p)
            assert q>3 and all(q%i for i in range(2,isqrt(q)+1))
            out=[]
            for j,s in enumerate(labels):
                d,=nums(s)
                def exponents(k):
                    x=1+2*k*(k+d)
                    return x,x+2
                bad=[]
                for r in range(q):
                    u,v=exponents(r)
                    assert gcd(u,v)==1
                    if (u*v)%q==0:bad.append(r)
                if bad:
                    # Repeating this class maintains the same obstruction.
                    r=bad[0]
                    for k in (r+q,r+2*q):
                        assert any(x%q==0 and (x//q)%2==1 for x in exponents(k))
                    assert (2**q+1)//3>1
                    continue
                # Solve the old-prime cases uniformly. At zero the product is
                # three, so the only exceptional old prime is handled separately.
                assert exponents(0)==(1,3) and all(x%3 for x in exponents(d))
                assert all(gcd((2**x+1)//3,(2**y+1)//3)==(2**gcd(x,y)+1)//3
                           for x,y in combinations(range(1,16,2),2))
                out.append(j)
            return out

        labels=list(a['options'].values())
        route={'Force':'exchange','Use':'parity','Claim':'asymptotic','Read':'filterpair','Realize':'spacing','Induct':'extend'}
        solve=locals()[route[labels[0].split()[0]]]
        answer=[]
        for premise in a['opening']:
            picked=solve(premise,labels)
            assert len(picked)==1
            answer.append(list(a['options'])[picked[0]])
        assert len(set(answer))==2
        return ''.join(answer)
    return check(spec)


def r53_aopse(spec):
    """Four independent global checks from public data; also accept options and openings alone."""
    def check(a):
        from fractions import Fraction as F
        from itertools import product,combinations
        from math import isqrt,prod
        from re import fullmatch,findall
        ctx='\n'.join([a.get('problem',''),*a.get('history',[])])
        def root(t):
            x=F(isqrt(t.numerator),isqrt(t.denominator))
            assert x*x==t
            return x
        def ortho(p,s):
            h=fullmatch(r'The seventh recorded triangle is ([A-J]{3})\.',p)[1]
            fixed='CEF CDI BFI ACH BCG EGJ'.split()
            if ctx.strip():assert 'CEF, CDI, BFI, ACH, BCG and EGJ' in ctx and 'Ten distinct points' in ctx
            tail=fullmatch(r'Record the orthocenters for ([A-J]{3}) and ([A-J]{3})\.',s).groups()
            T=fixed+[h]+list(tail)
            assert all(len(set(u)&set(v))<=1 for u,v in combinations(T,2))
            rows=[[F(int(c in t)) for c in 'ABCDEFGHIJ']for t in T]
            M=[row[:] for row in rows]
            pivots=[]
            for j in range(10):
                i=len(pivots)
                k=next((k for k in range(i,len(M)) if M[k][j]),None)
                if k is None:continue
                M[i],M[k]=M[k],M[i]
                M[i]=[x/M[i][j] for x in M[i]]
                for k,r in enumerate(M):
                    if i!=k:M[k]=[x-r[j]*y for x,y in zip(r,M[i])]
                pivots.append(j)
            u,=set(range(10))-set(pivots)
            v=[F(1)]*10
            for j,row in zip(pivots,M):v[j]=-row[u]
            assert all(v) and all(sum(x*y for x,y in zip(row,v))==0 for row in rows)
            # A displacement along a fixed axis requires this prescribed projection in each slot.
            if any(v.count(x)>2 for x in v):return True
            X=[x/(2*max(map(abs,v))) for x in v]
            Y=[(1 if i==X.index(x) else -1,1-x*x) for i,x in enumerate(X)]
            for sign in [1,-1]:
                assert all(y>0 and x*x+y==1 for x,(_,y) in zip(X,Y))
                assert len({(sign*x,y) for x,y in zip(X,Y)})==10
            # Horizontal sums vanish. The signed radicals Y are unchanged in both lifts.
            assert all(not sum(x*y for x,y in zip(row,X)) for row in rows)
            return False
        def ratio(p,s):
            h=int(fullmatch(r'The third omitted reading is at index ([34])\.',p)[1])
            if ctx.strip():assert 'M(0,2,0,2,1,2,0,1,1)' in ctx and 'indices 6 and 9' in ctx
            w=[0,2,0,2,1,2,0,1,1]
            t=list(map(int,fullmatch(r'Keep M\(([0-2](?:,[0-2]){8})\)\.',s)[1].split(',')))
            def det(a,b,c):
                return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3])for i in range(3))
            def col(i,j,m,q=1):
                return tuple(sum((-1)**r*q**(j-i-1-r)*v[j-1-r] for r in range(m))for v in ([1]*9,w,t))
            paths=[(0,h),(h,6),(6,9)]
            assert det(*(col(i,j,j-i,3)for i,j in paths))!=0
            D=[det(*M)for M in product(*[[col(i,j,m)for m in range(1,j-i+1)] for i,j in paths])]
            assert any(D)
            if min(D)>=0 or max(D)<=0:return True
            # Exact collision with ratio multiplier 2**v_i, normalized in common afterwards.
            v={3:(-3,4,-5,-4,6,-7,1,-2,10),4:(1,-2,3,-5,-11,12,1,-21,22)}[h]
            f=[F(2)**x for x in v]
            z=[F(1)]*9
            for i,j in paths:
                for k in range(i,j-1):
                    z[k+1]=z[k]*(f[k]**2-1)/(1-f[k]*f[k+1])
            y=[x*r for x,r in zip(z,f)]
            assert y!=z and min(z+y)>0
            for mask in ([1]*9,w,t):
                assert prod(x**e for x,e in zip(y,mask))==prod(x**e for x,e in zip(z,mask))
            for i,j in paths:
                for k in range(i,j-1):
                    assert y[k]*(y[k]+y[k+1])==z[k]*(z[k]+z[k+1])
            return False
        def band(p,s):
            lo,hi=(root(F(x)/6)for x in fullmatch(r'Assume (\d+/\d+) ≤ D ≤ (\d+/\d+)\.',p).groups())
            c,b=map(int,fullmatch(r'Take L\(v\)=(\d+)v\+(\d+)v²\.',s).groups())
            if ctx.strip():assert '972v²+1338v³−L(v)z' in ctx and 'D/6' in ctx
            # Exact interpolation in v,z of a polynomial of degrees at most 3,2.
            def slack(v,z):
                q=3-3*v
                r=1-3*v+z
                S=9-2*q
                P=q*q-6*r
                cleared=4*S**3+9*S*P+27*r*r-2*(9*S*S+9*P)
                return cleared-972*v*v-1338*v**3+(c*v+b*v*v)*z
            for v,z in product(range(4),range(3)):
                assert slack(v,z)==27*z*z+((c-486)*v+b*v*v)*z+12*v**3
            # H=(c-486)/d+b*d is positive convex; maximum at an endpoint.
            assert 0<lo<hi<F(1,2) and c>486 and b>0
            H,d=max(((c-486)/d+b*d,d) for d in (lo,hi))
            assert H<60 and all(27*u*u+H*u+12>0 for u in (0,-2,2))
            u=-H/54
            assert -2<u<0 and slack(d*d,d**3*u)==d**6*(12-H*H/108)
            ok=H*H<=4*27*12
            for y in (lo,hi):
                # cos(3 theta)=-1/3 gives the prescribed z at any admissible y.
                assert (slack(y*y,-F(2,3)*y**3)==0)==((c-486)/y+b*y==36)
            if ok:assert H==36
            else:assert slack(d*d,-F(2,3)*d**3)<0
            return ok
        def chord(p,s):
            A=int(fullmatch(r'The squared height is a²=(\d+)\.',p)[1])
            n,d,e=map(int,fullmatch(r'Use F\((\d+)α\)\+F\(\1γ\) ≤ (\d+)/(\d+)\.',s).groups())
            if ctx.strip():assert 'α=BQ/BP' in ctx and 'F(t)=t/(1+t)²' in ctx
            cap=F(d,e)
            q=F(1,A+1)
            r=q*n*n
            f=lambda t:t/(1+t)**2
            g=lambda w:((1+r)*w+4*r)/(1+r+w)**2
            for t in [F(n),root(r),F(1),F(3,2)]:assert g(t+r/t)==f(t)+f(r/t)
            assert g(2*root(r))<cap and f(F(n))+f(n*q)<cap
            # g'(w) has positive denominator and numerator of slope -(1+r).
            w=(1+r)-8*r/(1+r)
            assert w>2*root(r) and g(w)==(1+r)**2/(4*(1-r)**2)
            # Reconstruct the extremizer and verify its angle equation and two secants.
            u=2*q/(w/n+2*q)
            X=(1-u)**2-u*u/q
            assert 0<u<1 and 0<X<(1-u)**2 and X+A*u*u+2*u==1
            assert 2*n*u*(1-u)/((1-u)**2-X)==w and n*n*u*u/((1-u)**2-X)==r
            return g(w)<=cap
        labels=[]
        for p in a['opening']:
            f={'The seventh':ortho,'The third':ratio,'Assume':band,'The squared':chord}
            method,=[fn for stem,fn in f.items() if p.startswith(stem)]
            winner,=[k for k,s in a['options'].items() if method(p,s)]
            labels.append(winner)
        assert len(labels)==len(set(labels))==2
        return ''.join(labels)
    return check(spec)


def r53_aopsf(spec):
    """Recover both bounds directly from the visible data, using rational certificates."""
    def check(a):
        from fractions import Fraction as F
        from math import comb
        from re import fullmatch
        ctx='\n'.join([a.get('problem',''),*a.get('history',[])])
        def polygon(p,s):
            if ctx.strip():
                assert 'AB=2 and DN=1' in ctx and 'area of ABCDE minus the area of ABD' in ctx
            r=F(fullmatch(r'The division ratio AN/NB is (\d+/\d+)\.',p)[1])
            u,v,w=map(int,fullmatch(r'Use (\d+) CE² ≤ (\d+) \+ (\d+)K\.',s).groups())
            I,beta=F(v,u),F(w,u)
            m=(1-r)/(1+r)
            l=beta*(2+m*m)
            q=2*I-4-4*m*m
            assert 0<m<1 and q>0 and I>4 and l>0
            def P(t):return I*t**4+l*t**3+q*t*t+(l-8)*t+I-4
            def sub(x,y):return (x[0]-y[0],x[1]-y[1])
            def dot(x,y):return sum(a*b for a,b in zip(x,y))
            def det(x,y):return x[0]*y[1]-x[1]*y[0]
            def shape(t):
                a,b=m-1,m+1
                S=1+t*t
                A,B,D=(a,1),(b,1),(0,0)
                C,E=((b+t)/S,(1-b*t)/S),((a-t)/S,(1+a*t)/S)
                assert -a/b==r and b-a==2
                L=[A,B,C,D,E]
                for j,X in enumerate(L):
                    Y=L[(j+1)%5]
                    assert all(det(sub(Y,X),sub(Z,X))<0 for Z in L if Z!=X and Z!=Y)
                assert dot(sub(C,B),C)==dot(sub(E,A),E)==0
                assert dot(B,C)>0 and dot(A,E)>0 and -det(B,C)/dot(B,C)==t==det(A,E)/dot(A,E)
                area=-sum(det(X,Y) for X,Y in zip(L,L[1:]+L[:1]))/2
                K=area-1
                d=dot(sub(C,E),sub(C,E))
                assert K==(2+m*m)*t/S and d==4*((1+t)**2+m*m*t*t)/(S*S)
                assert (I+beta*K-d)*S*S==P(t)
            assert P(0)>0 and P(1)>0
            for t in [F(1),F(2,5),F(1,4)]:shape(t)
            # P(t) - q*t^2 is convex on t>=0. Its tangent gives a quadratic global minorant.
            for x in [F(1,4),F(2,5)]:
                if P(x)<0:return False
                slope=4*I*x**3+3*l*x*x+2*q*x+l-8
                if slope*slope<4*q*P(x):return True
            raise AssertionError('No lower support or admitted counterexample')
        def remainder(p,s):
            if ctx.strip():
                assert 'product one' in ctx and '500 Σ x_i/(x_i²+4)' in ctx and '60 Σ x_i + 40n' in ctx
            L,U=map(F,fullmatch(r'All entries lie in \[([\d/]+),([\d/]+)\]\.',p).groups())
            a,b,c=map(int,fullmatch(r'Take G\(x\)=\((\d+)x\+(\d+)\)/\(x²\+(\d+)\)\.',s).groups())
            P=[160*c-4*b,60*c-4*a,160-b,60-a]
            D=[4*c,0,c+4,0,1]
            def val(V,t):return sum(c*t**i for i,c in enumerate(V))
            def f(x):return 60*x+40-500*x/(x*x+4)-(x-1)**2*(a*x+b)/(x*x+c)
            assert 0<L<1<U and min(a,b,c)>0 and val(P,1)>0
            # Equality of the two formulas after clearing denominators, degree <=5.
            for x in map(F,range(1,7)):assert val(D,x)*f(x)==(x-1)**2*val(P,x)
            def shifted(V,z):
                return [sum(v*comb(i,j)*z**(i-j) for i,v in enumerate(V) if i>=j) for j in range(len(V))]
            def good(lo,hi):
                # Positive shifted coefficients, or decreasing endpoint minimum by a secant factor.
                if min(shifted(P,lo))>=0:return True
                if val(P,hi)<0:return False
                # P(t)-P(hi)=(t-hi)*Q(t); Q convex so its maximum is at an endpoint.
                def Q(t):return P[1]+P[2]*(t+hi)+P[3]*(t*t+t*hi+hi*hi)
                return P[3]>=0 and max(Q(lo),Q(hi))<=0
            R=[0]*9
            for i,u in enumerate(P):
                for j,v in enumerate(D):
                    R[i+5-j]+=u*v
                    R[3-i+j]+=u*v
            for x in map(F,range(1,12)):
                assert (f(x)+f(1/x))*val(D,x)*x**5*val(D,1/x)==(x-1)**2*val(R,x)
            assert min(shifted(R,1))>0 or (min(U,1/L)<=3 and good(F(0),F(3)))
            if good(L,U):return True
            # Explicit finite lists. Test the actual sum, not just the one-entry polynomial.
            for n,t in [(3,F(3,5)),(16,F(41,40)),(110,F(101,100))]:
                x=t**(-n)
                if all(L<=z<=U for z in (x,t)) and n*f(t)+f(x)<0:
                    assert x*t**n==1 and f(x)<0
                    return False
            raise AssertionError('No interval proof or product-one witness')
        result=[]
        for p in a['opening']:
            rule=polygon if p.startswith('The division ratio') else remainder
            k,=[key for key,s in a['options'].items() if rule(p,s)]
            result.append(k)
        assert len(set(result))==len(result)==2
        return ''.join(result)
    return check(spec)


def r53_hle(spec):
    """HLE 5.3. Recompute decisions using only question text and candidate actions."""


    def _unique(pairs):
        key,=[k for k,works in pairs if works]
        return key


    def _diskgap(a):
        import re
        from fractions import Fraction as F
        text="\n".join(a["history"])
        energy=r"E=∑ n\(n−4\)a_n²"
        assert ("E=D−4A" in text or re.search(energy,text)) and "a_n≥0" in text and "starting at n=5" in text
        u=-F(re.search(r"f\(i\)=−([0-9/]+)",text)[1])
        base=F(re.search(r"(?:E|"+energy+r")>([0-9/]+)",text)[1])
        cutoff=int(re.search(r"(?:degree at most|through degree) (\d+)",text)[1])
        assert cutoff%4==0
        def optimum(v,K):
            # One unit of mass costs the reciprocal sum inverted on each class.
            w=[4*r+F(r*r,K) if K else 4*r for r in (1,2,3,4)]
            def masses(x):
                return [(x+v)/2,(1-x-u)/2,(x-v)/2,(1-x+u)/2]
            slope=(1,-1,1,-1)
            x=-sum(t*z*s for t,z,s in zip(w,masses(F(0)),slope))*2/sum(w)
            m=masses(x)
            assert min(m)>0 and sum(m)==1 and m[3]-m[1]==u and m[0]-m[2]==v
            if K:
                for r,t,z in zip((1,2,3,4),w,m):
                    assert sum(z*t/(n*(n-4))for n in range(4+r,4*K+r+1,4))==z
            return sum(t*z*z for t,z in zip(w,m))
        def classify(v):
            inf=optimum(v,0)
            assert optimum(v,cutoff//4)>base
            if inf<base:
                assert optimum(v,128)<base
                return "Refute"
            if inf>base:
                return "Prove"
            # Infinite equality would force sum n a_n to diverge at 1.
            assert optimum(v,256)>inf and optimum(v,256)<optimum(v,128)
            return "Keep"
        assert {classify(t)for t in (F(1,5),F(1,4),F(1,3))}=={"Keep","Prove","Refute"}
        def choose(o):
            act=classify(F(re.search(r"v=([0-9/]+)",o)[1]))
            return _unique((k,v.startswith(act)) for k,v in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _cellreturns(a):
        from fractions import Fraction as F
        from itertools import product
        import re
        text="\n".join(a["history"])
        R=F(re.search(r"R=([0-9/]+)",text)[1])
        e=F(re.search(r"\|x−y\|≤([\d.]+)\.",text)[1])
        assert R==F(21,4) and "0<x,y<1/4" in text
        lines=range(-5,6)
        assert 4*len(lines)==44 and F(2)*R/4-F(1,16)>1
        def losses(x,y):
            assert 0<x<R-5 and 0<y<R-5 and abs(x-y)<=e
            assert all((i-x)**2+(j-y)**2!=R*R for i,j in product(lines,repeat=2))
            # Two crossings internal to the same unit side give one return.
            sq=[(R*R-(i-t)**2,w*w) for t,w in [(x,y),(y,x)]for i in lines]
            assert all(d>0 for d,b in sq)
            return sum(d<b for d,b in sq)
        def best(s):
            c=s/2
            assert 0<c-e/2<c+e/2<F(1,4)
            # Left excess R²−(5+x)²−(s−x)² strictly decreases with x.
            # Bottom excess increases with x. Their maximum is least at x=s/2.
            E=lambda x:R*R-(5+x)**2-(s-x)**2
            top=2 if E(c)<0 else int(E(c+e/2)<0)
            assert max(losses(c+w,c-w)for w in (-e/2,F(0),e/2))==top
            return top
        assert {best(F(j,1000)) for j in (483,488,489)}=={0,1,2}
        def choose(o):
            top=best(F(re.search(r"x\+y=([\d.]+)\.",o)[1]))
            return _unique((k,int(v.split()[1])==top)for k,v in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _branchchart(a):
        from fractions import Fraction as F
        from itertools import product
        import re
        text="\n".join(a["history"])
        assert "six negative" in text and ("−r Xᵀ" in text or "(0,s; −r s,0)" in text) and "r+1/r" in text
        l,h,m,n,p,q=map(F,re.findall(r"\b0\.\d+",text))
        assert 0<l<h<m<n<p<q<1 and 2*n*n-1<l and 2*q*q-1<m
        # Uniform ordering of the chart costs follows by the cosine double-angle
        # formula applied to pi/2−alpha. Each reflected index has positive cost.
        bands=[(l,h)]*4+[(m,n)]*2+[(p,q)]*2
        def minimize(r):
            assert r>1 and (r*r+1)/r==r+1/r
            # Plane eigenvalue product of the symmetric part for |sin theta|=y.
            det=lambda y:1-y*y-(r-1)**2*y*y/(4*r)
            assert all(det(b)*det(c)>0 for b,c in bands)
            high={i for i,(b,c) in enumerate(bands) if det(b)<0}
            choices=[]
            for word in product("DR",repeat=8):
                idx=[i for i,v in enumerate(word)if v=="R"]
                low=[i for i in idx if i not in high]
                if len(high)+2*len(low)==6:
                    # Principal branches on high modes cost less. For equal counts
                    # of low reflections, the largest indices maximize the saving.
                    choices.append(((len(idx)-len(low),-sum(low)),"".join(word)))
            choices.sort()
            assert choices[0][0]<choices[1][0]
            return choices[0][1]
        words={t.split()[3]for t in a["options"].values()}
        assert words=={minimize(r)for r in (F(3),F(17,4),F(25,4))}
        def choose(o):
            word=minimize(F(re.search(r"r=([0-9/]+)",o)[1]))
            return _unique((k,word in t.split())for k,t in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _titlerolls(a):
        import re
        from itertools import combinations,product
        from fractions import Fraction
        text=a["history"][0]
        N=int(re.search(r"(\d+) (?:readable|rows)",text)[1])
        counts=re.findall(r"[POFV]=(\d+)",text)
        if not counts:
            counts=re.search(r"P,O,F,V of counts ([\d,]+) respectively",text)[1].split(",")
        p,b,f,v=map(int,counts)
        def splits(n,x,y,z,c,d,e):
            # Strata 11,10,01,00 of two binary marks. Return all allocations of a third.
            lo=max(0,z+d-x,z+e-y,d+e-c)
            hi=min(z,d,e,n-x-y-c+z+d+e)
            return [(i,d-i,e-i,c-d-e+i)for i in range(lo,hi+1)]
        def ok(u,t):
            s,g,h,j,z=map(int,re.findall(r"\d+",t))
            G=[[N,p,b,f,v],[p,p,u,s,g],[b,u,b,h,j],[f,s,h,f,z],[v,g,j,z,v]]
            for i,k,l in combinations(range(1,5),3):
                assert len(splits(N,G[0][i],G[0][k],G[i][k],G[0][l],G[i][l],G[k][l]))>=2
            # Check strict positivity of the real Gram matrix via Schur complements.
            while G:
                d=G[0][0]
                assert d>0
                G=[[G[i][j]-Fraction(G[i][0]*G[0][j],d)for i in range(1,len(G))]
                   for j in range(1,len(G))]
            caps=(u,p-u,b-u,N-p-b+u)
            left=splits(N,p,b,u,f,s,h)
            right=splits(N,p,b,u,v,g,j)
            for C,D in product(left,right):
                both=[max(0,c+d-q)for c,d,q in zip(C,D,caps)]
                remain=z-sum(both)
                if remain<0:
                    continue
                for i,(c,d)in enumerate(zip(C,D)):
                    x=min(remain,min(c,d)-both[i])
                    both[i]+=x
                    remain-=x
                if not remain:
                    assert sum(both)==z and all(0<=w<=min(c,d) and c+d-w<=q
                                              for w,c,d,q in zip(both,C,D,caps))
                    return True
            # Exclusion certificate by complementing V, optionally O as well.
            assert b*2==N
            pairs=s+(p-g)+(f-z)
            assert pairs+min(u+h+b-j,p-u+f-h+N-v-b+j)<p+b+f-v
            return False
        assert all(ok(48,t)for t in a["options"].values())
        def choose(o):
            u=int(re.search(r"PO is (\d+)",o)[1])
            return _unique((k,ok(u,t))for k,t in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def check(a):
        visible=a["problem"]
        for key,solve in [("boundary energy",_diskgap),("square grid",_cellreturns),
                          ("family of real matrices",_branchchart),("archive index",_titlerolls)]:
            if key in visible:
                return solve(a)
        raise ValueError("Unknown problem")
    return check(spec)


def r53_hleb(spec):
    """HLE 5.3b. The checkers take visible data only."""


    def _pick(items):
        letter,=[k for k,v in items if v]
        return letter


    def _seamslide(a):
        import re
        raw="\n".join(a["history"])
        n,m=map(int,re.search(r"(\d+) columns and (\d+) cyclic rows",raw).groups())
        assert "at least three" in raw and m%2==0
        # Maximal occupancy forces every column to tie and every vertical flank to
        # be supported once. Spacing forbids both flanks using the same side.
        # In the lift a strand therefore keeps its slope. Opposite slopes collide
        # or become adjacent since the relative row changes by two each step.
        assert all(any((r+2*j)%m in (0,1)for j in range(m//2))for r in range(m))
        def least(h):
            def adj(x,y):
                return ((x,(y-1)%m),(x,(y+1)%m),
                        ((x+1)%n,(y+(h if x==n-1 else 0))%m),
                        ((x-1)%n,(y-(h if x==0 else 0))%m))
            sizes=[]
            for slope in (1,-1):
                start={j*(h+slope*n)%m for j in range(m)}
                if any((r+t)%m in start for r in start for t in (1,2)):
                    continue
                stones={(x,(y+slope*x)%m)for x in range(n)for y in start}
                assert len(stones)==len(start)*n
                unseen=0
                for x in range(n):
                    for y in range(m):
                        degree=sum(b in stones for b in adj(x,y))
                        if (x,y)in stones:
                            assert degree==0
                        else:
                            assert degree!=1
                            unseen+=degree==0
                assert unseen
                sizes.append(len(stones))
            return min(sizes)
        def parse(v):
            r,s=map(int,re.search(r"(\d+) times (\d+)",v).groups())
            return r*s
        opts={k:parse(t)for k,t in a["options"].items()}
        assert {least(h)for h in (19,21,31)}==set(opts.values())
        def choose(o):
            bound=least(int(re.search(r"h=(\d+)",o)[1]))
            return _pick((k,v==bound)for k,v in opts.items())
        return "".join(map(choose,a["opening"]))


    def _welcome(a):
        import re
        raw="\n".join(a["history"])
        read=lambda s:dict(re.findall(r"([A-E]) (\d{6})",s))
        tables=re.findall(r"(?m)^[A-E] \d{6}(?: +[A-E] \d{6})+$",raw)
        if tables:
            staff,cycles=map(read,tables)
        else:
            staff=read(raw)
            fixed=re.search(r"cycles for A,C,E are (\d{6}),(\d{6}),(\d{6})",raw)
            cycles=dict(zip("ACE",fixed.groups()))
        assert set(staff)==set("ABCDE") and set(cycles)==set("ACE")
        welcomes=[set(s.split(","))for s in re.findall(r"\{([\d,]+)\}",raw)]
        assert len(welcomes)==2
        def out(block,order,j):
            row=order[block]
            return staff[block][int(row[row.index(j)-1])-1]
        def works(o,t):
            order={**cycles,"B":re.search(r"\d{6}",o)[0],"D":re.search(r"\d{6}",t)[0]}
            assert all(sorted(r)==list("123456")for r in [*staff.values(),*order.values()])
            if tables:
                for b in "ACE":
                    assert "".join(out(b,order,i)for i in "123456") in raw
            def paths(first):
                # Cut immediately before first, try each possible new first guide.
                for start in "123456":
                    j=start
                    seats={}
                    for n in range(5):
                        b="ABCDE"[(first+n)%5]
                        seats[b]=j
                        j=out(b,order,j)
                    yield j==start,seats["A"]in welcomes[0],seats["C"]in welcomes[1]
            closed=[(x,y)for loop,x,y in paths(0)if loop]
            assert any(x for x,y in closed)and any(y for x,y in closed)
            assert all(any(x and y for _,x,y in paths(j))for j in range(5))
            return any(x and y for x,y in closed)
        return "".join(_pick((k,works(o,t))for k,t in a["options"].items())for o in a["opening"])


    def _tracefold(a):
        import re
        from fractions import Fraction as F
        raw=" ".join(" ".join(a["history"]).split())
        span=re.search(r"from (\d+\.\d+) to (\d+\.\d+)",raw) or re.search(r"(\d+\.\d+)≤d≤(\d+\.\d+)",raw)
        lo,hi=map(F,span.groups())
        assert "center (3,4)" in raw and "radius √41" in raw
        assert 4*25*32>24**2  # strict convexity of the square root on this line
        def curve(m):
            assert m+F(12,25)>0
            def axis(d):
                # Determine which coordinate varies by comparing the two positive
                # square roots directly. No threshold formula or rounded radicals.
                sq=lambda t:25*t*t+24*t+32
                r,l=sq(m+d),sq(m-d)
                assert r>l>0
                z=r-l-36*d*d
                assert z<=0 or z*z!=144*d*d*l
                return "U" if z>0 and z*z>144*d*d*l else "V"
            # Rationalizing the positive secant puts a strictly increasing sum
            # of two convex conjugate arguments in the denominator.
            return axis(lo)+axis(hi)
        assert {curve(F(i,100))for i in (39,51,63)}=={v.split()[3]for v in a["options"].values()}
        def choose(o):
            chart=curve(F(re.search(r"m=(\d+\.\d+)",o)[1]))
            return _pick((k,chart in v.split())for k,v in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def _stripinduction(a):
        from fractions import Fraction as F
        from math import comb,lcm
        import re
        text="\n".join(a["history"])
        assert "u=x+2y" in text and "v=2x−y" in text and "T=3x−y" in text
        j,k=map(int,re.search(r"exp\(t\(x/(\d+)\+y/(\d+)\)\)",text).groups())
        assert re.search(r"height (?:0 to )?2π",text) and "exp u)^10" in text and "exp v)^4" in text
        def offset(t):
            x,y=F(t,j),F(t,k)
            p,q=(x+2*y)/5,(2*x-y)/5
            assert p+2*q==x and 2*p-q==y and 0<p<9 and 0<q<3
            # Each operator I−phase*shift drops exactly one degree at unit
            # phase, and preserves the leading power otherwise. Check independently
            # by expanding all four horizontal terms over exact roots of unity.
            m=lcm(p.denominator,q.denominator)
            def nonzero(w):
                if m==1:return bool(w[0])
                if m==4:return w[0]!=w[2] or w[1]!=w[3]
                assert m==5
                return len(set(w))!=1
            def degree(d):
                for b in range(d,-1,-1):
                    w=[0]*m
                    for phase,s,sign in ((0,0,1),(p,1,-1),(q,7,-1),(p+q,8,1)):
                        w[int(m*phase)%m]+=sign*comb(d,b)*s**(d-b)
                    if nonzero(w):
                        return b
                return -1
            shift=int(p.denominator==1)+int(q.denominator==1)
            for i in (0,1,2,3,11,40):
                assert [e for e in range(3)if degree(i+e)==i]==[shift]
            return shift
        assert {offset(t)for t in (12,15,60)}=={0,1,2}
        def choose(o):
            e=offset(int(re.search(r"t=(\d+)",o)[1]))
            return _pick((k,int(re.search(r"r=(\d+)",t)[1])==e)for k,t in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def check(a):
        for phrase,f in (("placement of diamonds",_seamslide),("five departments",_welcome),
                         ("moving circles",_tracefold),("residue proof",_stripinduction)):
            if phrase in a["problem"]:
                return f(a)
        raise ValueError("Unrecognized question")
    return check(spec)


def r53_hlec(spec):
    """Exact decisions for the third HLE 5.3 set. Only visible fields are read."""


    def _one(pairs):
        choice,=[k for k,yes in pairs if yes]
        return choice


    def _auditpairs(a):
        from fractions import Fraction as F
        from itertools import product
        import re
        text=" ".join(" ".join(a["history"]).split()).replace("−","-")
        def read(prefix):
            return [F(v)for v in re.search(prefix+r"\(([-\d/,]+)\)",text)[1].split(",")]
        r,f,g=map(read,("r=","(?:f=|proportional to )","(?:g=|plus t times )"))
        assert len(r)==len(f)==len(g)==8 and "1,a,b,c,abc" in text.replace(" ","")
        def dot(x,y):
            return sum(u*v for u,v in zip(x,y))
        def lost(t):
            # Reduce the actual audit matrix to find its invisible perturbation.
            rows=list(zip(*[(1,i,j,k,i*j*k)for i,j,k in product((-1,1),repeat=3)]))
            for i,j in re.findall(r"([1-8])([1-8])",t):
                rows.append([int(z in (int(i),int(j)))for z in range(1,9)])
            M=[list(map(F,line))for line in rows]
            piv=[]
            for j in range(8):
                k=len(piv)
                idx=next((i for i in range(k,len(M))if M[i][j]),None)
                if idx is None:
                    continue
                M[k],M[idx]=M[idx],M[k]
                M[k]=[x/M[k][j]for x in M[k]]
                for i in range(len(M)):
                    if i!=k:
                        M[i]=[u-M[i][j]*v for u,v in zip(M[i],M[k])]
                piv.append(j)
            h,=set(range(8))-set(piv)
            du=[F(1,8)]*8
            for i,j in enumerate(piv):
                du[j]=-M[i][h]/8
            dv=[-x*y for x,y in zip(r,du)]
            assert all(dot(line,du)==0 for line in rows) and max(map(abs,du+dv))<=F(1,4)
            # Start at one half in every cell and perturb the two unobserved means.
            assert all((x*y+z)/(2*(1+x))==0 for x,y,z in zip(r,du,dv))
            return dv
        moves={k:lost(t) for k,t in a["options"].items()}
        def choose(t):
            w=[u+t*v for u,v in zip(f,g)]
            assert min(w)>0
            return _one((k,dot(w,dv)==0)for k,dv in moves.items())
        assert len({choose(v)for v in (2,3,4)})==3
        return "".join(choose(int(re.search(r"t=(\d+)",o)[1]))for o in a["opening"])


    def _looprange(a):
        from fractions import Fraction as F
        import re
        text="\n".join(a["history"])
        A=tuple(map(int,re.search(r"(?:at A writes|From A, loop with) \((\d+),(\d+)\)",text).groups()))
        tail=int(re.search(r"\(q,(\d+)\)",text)[1])
        assert "d_j/2^j" in text and "at A" in text
        def score(word,z=0):
            return sum(F(v,2**i)for i,v in enumerate(word))+F(z,2**len(word))
        def fixed(word):
            return score(word)/(1-F(1,2**len(word)))
        def yes(q,t):
            left,right=[tuple(map(int,s.split(",")))for s in re.findall(r"\(([\d,]+)\)",t)]
            B=(q,tail)
            x,y=map(fixed,(A,B))
            assert x==60==fixed(left+right) and max(A+B+left+right)<=40
            ok=score(left,y)==x and score(right,x)==y
            # At a mismatch these equal-length returns encode distinct infinite
            # binary streams injectively. Stopping prefixes converge rationally.
            r,s=left+right+A,left+B+right
            assert len(r)==len(s)==8 and (score(r)==score(s))==ok
            if not ok:
                d=abs(score(r)-score(s))
                assert d>d/(2**len(r)-1)
            return ok
        def choose(q):
            return _one((k,yes(q,t))for k,t in a["options"].items())
        assert len({choose(v)for v in (30,33,36)})==3
        return "".join(choose(int(re.search(r"q=(\d+)",o)[1]))for o in a["opening"])


    def _diaglines(a):
        from fractions import Fraction as F
        from itertools import product
        import re
        text="\n".join(a["history"])
        p,q=[F(v)for v in re.search(r"AC=BD=([\d/]+) and AD=BC=([\d/]+)",text).groups()]
        assert "three-dimensional" in a["problem"]
        def possible(w,z):
            # Orient B,C,D so the three products with A are positive. Three-by-three
            # principal blocks are positive definite for every independent sign choice.
            assert 2*max(p,q,w,z)<1
            count=0
            for i,j,k in product((1,-1),repeat=3):
                # Schur complement of the positive two-by-two AB block.
                def proj(x,y,b,c):
                    return (x*b+y*c-w*(x*c+y*b))/(1-w*w)
                h=1-proj(p,i*q,p,i*q)
                l=1-proj(q,j*p,q,j*p)
                c=k*z-proj(p,i*q,q,j*p)
                assert h>0 and l>0
                if i==j==k==1:
                    assert h*l>c*c
                if h*l==c*c:
                    # Realize the two normal coordinates as sqrt(h) and c/sqrt(h).
                    assert c*c/h==l
                    count+=1
            return count>0
        def choose(w):
            return _one((k,possible(w,F(re.search(r"as ([\d/]+)",t)[1])))for k,t in a["options"].items())
        assert len({choose(w)for w in (F(1,5),F(3,10),F(2,5))})==3
        return "".join(choose(F(re.search(r"AB is ([\d/]+)",o)[1]))for o in a["opening"])


    def _splicestart(a):
        import re
        from fractions import Fraction as F
        text="\n".join(a["history"])
        U,L,V=map(int,re.search(r"y\(−√(\d+)\)=(\d+), y\(√\d+\)=√(\d+)",text).groups())
        assert re.search(r"E(?:\(u\))?=9\+u²/4",text) and re.search(r"L_a(?:\(u\))?=9\+au−a²",text) and U==8
        def final(value):
            # Endpoint slopes are roots of a monic quadratic with known sum.
            b,c=[v for v in range(U+1)if 9+U*v-v*v==value]
            assert b+c==U and 0<2*b<U<2*c and 9-c*c<0
            return F(b)
        left,right=map(final,(L*L,V))
        assert 0<left<right<3
        # Each line can touch E at only one place. Thus contacts have no gaps.
        # Common initial slope x lies in [0,left]. Integrate actual pieces directly.
        def measure(x):
            def branch(t):
                l=lambda s,u:(9-s*s)*u+s*u*u/2
                e=lambda u:9*u+u**3/12
                assert 0<=2*x<=2*t<U and 9-x*x>0
                for s in (x,t):
                    assert 9+2*s*s-s*s==9+(2*s)**2/4
                return l(x,2*x)+e(2*t)-e(2*x)+l(t,F(U))-l(t,2*t)
            return 6*(branch(left)+branch(right))
        high,low=measure(F(0)),measure(left)
        assert high>low
        def choose(n):
            # Only the two initial deficits vary. Their total increases as 8 x³.
            assert low<=n<=high
            cube=(high-n)/8
            assert 0<=cube<=left**3
            x,=[v for v in (F(0),F(1,2),left) if v**3==cube]
            assert measure(x)==n
            plans={"Use":0<x<left,"Keep":x==left,"Begin":x==0}
            return _one((k,plans[v.split()[0]])for k,v in a["options"].items())
        assert len({choose(v)for v in (low,high,measure(F(1,2)))})==3
        return "".join(choose(int(re.search(r"N=(\d+)",o)[1]))for o in a["opening"])


    def check(a):
        for phrase,solve in (("grouped audit",_auditpairs),("stream of nonnegative",_looprange),
                             ("Four rods",_diaglines),("positive C¹",_splicestart)):
            if phrase in a["problem"]:
                return solve(a)
        raise ValueError("Unrecognized problem")
    return check(spec)


def r53_hled(spec):
    """HLE 5.3d. Decisions use the visible fields and the mathematical constraints."""


    def _sole(cases):
        letter,=[k for k,p in cases if p]
        return letter


    def _arcphase(a):
        from fractions import Fraction as F
        import re
        from collections import Counter
        assert "|x|≤a" in a["history"][0] and "quadrant" in "\n".join(a["history"])
        def fold(x):
            return min(x%2,(-x)%2)
        def word(t):
            # A single quadrant spends fraction a^(2/3) inside the coordinate cutoff.
            q,=[F(j,8)for j in range(1,9)if F(j,8)**3==t]
            h=4*q*q
            signed=[(j*h+1)%2-1 for j in range(1,4)]
            assert all(0<abs(x)<1 for x in signed)
            # For 0<u,delta<1, the two folds are distinct. Test the two-atom joint
            # law at each affine piece and each breakpoint, plus the marginal laws.
            breaks=sorted({F(0),F(1)}|{v for x in signed for v in (abs(x),1-abs(x))})
            checks=breaks+[(x+y)/2 for x,y in zip(breaks,breaks[1:])]
            def represents(v):
                letters=re.search(r"[+−]{3}",v)[0]
                d=[abs(x)*(1 if s=="+" else -1)for x,s in zip(signed,letters)]
                works=True
                for u in checks:
                    truth=Counter(tuple(fold(z+j*h)for j in range(1,4))for z in (u,-u))
                    model=Counter(tuple(fold(u+s*x)for x in d)for s in (1,-1))
                    for i in range(3):
                        assert sorted(x[i]for x in truth.elements())==sorted(x[i]for x in model.elements())
                    works &= truth==model
                assert works==all(x*y==z*z for x,y,z in zip(d,[e*(1 if signed[0]>0 else -1)for e in signed],signed))
                return works
            return _sole((k,represents(v))for k,v in a["options"].items())
        assert len({word(F(t,512))for t in (1,27,125)})==3
        return "".join(word(F(re.search(r"a=([\d/]+)",o)[1]))for o in a["opening"])


    def _waystock(a):
        import re
        text="\n".join(a["history"])
        C=int((re.search(r"at most (\d+) liters",text) or re.search(r"Capacity (\d+) includes",text))[1])
        pool=int((re.search(r"holds (\d+) liters",text) or re.search(r"(\d+)-liter depot",text))[1])
        assert ("length 7−x" in text and "length 2 to settlement" in text) or ("(x,2)" in text and "(7−x,2)" in text)
        def cost(q,d):
            # k outward traversals imply k−1 returns. The capacity cut is necessary
            # even for interleaved trips. Build full round trips then one last trip.
            assert 0<2*d<C
            k=1
            while q+(2*k-1)*d>k*C:
                k+=1
            start=q+(2*k-1)*d
            cur=start
            end=0
            for _ in range(k-1):
                assert cur>=C
                cur-=C
                end+=C-2*d
            assert d<=cur<=C and end+cur-d==q
            assert all(j*C-(2*j-1)*d<q for j in range(1,k))
            return start
        def choose(x):
            def fits(v):
                u,w=map(int,re.findall(r"\d+",v))
                left,right=cost(cost(u,2),x),cost(cost(w,2),7-x)
                assert max(left,right)<=pool and u+w+11<pool
                return left+right<=pool
            return _sole((k,fits(t))for k,t in a["options"].items())
        assert len({choose(i)for i in (2,3,5)})==3
        return "".join(choose(int(re.search(r"x=(\d+)",o)[1]))for o in a["opening"])


    def _railorder(a):
        from itertools import combinations
        from math import isqrt
        import re
        text="\n".join(a["history"])
        L,W,H=map(int,re.findall(r"\[0,(\d+)\]",text))
        R=int(re.search(r"radius[ -](\d+)",text)[1])
        assert H==2*R and W-R==113 and R==25
        def choose(h):
            y={"A":R,"B":R+h,"C":W-R}
            def req(l,r):
                b=max(0,H**2-(y[l]-y[r])**2)
                assert isqrt(b)**2==b
                return isqrt(b)
            def span(w):
                xs=[0]
                for i in range(1,len(w)):
                    xs.append(max(xs[j]+req(w[j],w[i])for j in range(i)))
                assert all((xs[i]-xs[j])**2+(y[w[i]]-y[w[j]])**2>=H**2
                           for i,j in combinations(range(len(w)),2))
                return xs[-1]
            def fits(t):
                w=re.search(r"[ABC]{9}",t)[0]
                assert sorted(w)==list("AAABBBCCC")
                assert sum(req(x,z)for x,z in zip(w,w[1:]))==132
                assert max(span(w[1:]),span(w[:-1]))<=L-H
                assert span(w)<=L-H+6
                return span(w)<=L-H
            return _sole((k,fits(t))for k,t in a["options"].items())
        return "".join(choose(int(re.search(r"h=(\d+)",o)[1]))for o in a["opening"])


    def _runvisits(a):
        import re
        from fractions import Fraction as F
        text="\n".join(a["history"])
        assert "ceil(2^n/n^k)" in text and "ceil(2^n n^(k−1))" in text and "2^(−n)" in text
        assert "k=t+E" in text and "fair bit" in text
        assert "For either value of E, all gate and coin draws are independent, each with success probability 2^(−n) in stage n." in text
        def conditional(k):
            # Polynomial powers of n after exponential factors cancel. Ceilings
            # do not change the orders. Compare visits with independent run hits.
            runs,coins=-k,k-1
            assert runs+coins==-1
            p=runs+min(0,coins)
            return int(p>=-1)
        def choose(t):
            prob=F(conditional(t)+conditional(t+1),2)
            levels={"half.":F(1,2),"one.":F(1),"zero.":F(0)}
            return _sole((k,levels[v.split()[-1]]==prob)for k,v in a["options"].items())
        assert len({choose(i)for i in range(3)})==3
        return "".join(choose(int(re.search(r"t=(\d+)",o)[1]))for o in a["opening"])


    def _terminalrise(a):
        from fractions import Fraction as F
        import re
        text="\n".join(a["history"])
        assert "p³(log p)^a" in text and "(log p)² sin² p" in text and "π/√(1+L²)" in text
        def choose(k):
            # On dyadic shells [r,2r] containing many periods, the periodic
            # integral with L=log r or log(2r) scales as r/L. Thus energy
            # increments scale as r^4 (log r)^(k−1). Earlier shells are bounded
            # by a geometric series since k−1>=0.
            shell=(3+1,k-1)
            assert shell[1]>=0
            speed=tuple(F(p,2)for p in shell)
            assert speed[0]>1    # finite time, by integrating 1/speed
            tail=(1-speed[0],-speed[1])  # powers for dy/dp
            assert tail[0]==-1
            power=tail[1]+1     # integrate in log p
            def valid(v):
                if "bounded" in v:return power<0
                if "log log" in v:return power==0
                assert "√(log p)" in v
                return power==F(1,2)
            return _sole((label,valid(v))for label,v in a["options"].items())
        assert len({choose(i)for i in (2,3,4)})==3
        return "".join(choose(int(re.search(r"a=(\d+)",o)[1]))for o in a["opening"])


    def _pathbalance(a):
        import re
        text="\n".join(a["history"])
        assert "(5−d,5,5+d)" in text and "W_j²+(z−W_j)²/(s a_j)" in text
        direct=list(map(int,re.findall(r"−1/\(1\+(\d+)s\)",text)))
        if not direct:
            for count,rate in re.findall(r"−(\d*)z²/\(1\+(\d+)s\)",text):
                direct.extend([int(rate)]*int(count or 1))
        assert direct==[3,3,9]
        def route(d):
            rates=[5-d,5,5+d]+direct
            assert min(rates)>0
            # Multiply the minimized terminal coefficient by the product of all
            # positive denominators. The signed numerator is computed independently.
            w=[0]*len(rates)
            for i in range(len(rates)):
                p=[1 if i<3 else -1]
                for j,v in enumerate(rates):
                    if i!=j:
                        p=[x+v*y for x,y in zip(p+[0],[0]+p)]
                w=[x+y for x,y in zip(w,p)]
            assert w[:2]==[0,0]
            signs=[x>0 for x in w if x]
            assert signs
            if all(signs):
                return "Prove"
            if not any(signs):
                return "Exhibit"
            # Opposite endpoint signs imply a balance point. One sign variation
            # also rules out further positive roots.
            assert signs[0]!=signs[-1] and sum(x!=y for x,y in zip(signs,signs[1:]))==1
            return "Locate"
        assert len({route(d)for d in (2,3,4)})==3
        def choose(o):
            action=route(int(re.search(r"d=(\d+)",o)[1]))
            return _sole((k,v.startswith(action))for k,v in a["options"].items())
        return "".join(map(choose,a["opening"]))


    def check(a):
        for label,f in (("astroid",_arcphase),("two settlements",_waystock),("solid balls",_railorder),
                        ("marked set",_runvisits),("third-order",_terminalrise),("real symmetric",_pathbalance)):
            if label in a["problem"]:
                return f(a)
        raise ValueError("Unknown problem")
    return check(spec)


def r53_hlee(spec):
    """Checks on the visible data. All eliminations and limit coefficients are exact."""


    def check(a):
        from fractions import Fraction as F
        from itertools import permutations,combinations,product
        from collections import Counter
        import re

        problem=a["problem"]
        text=" ".join(" ".join(a["history"]).split())
        opts=a["options"]

        def select(decide):
            result=[]
            for sentence in a["opening"]:
                flags={k:decide(sentence,v)for k,v in opts.items()}
                label,=[k for k,ok in flags.items()if ok]
                result.append(label)
            assert len(set(result))==2
            return "".join(result)

        def nullspace(M):
            R=[[F(t)for t in row]for row in M]
            n=len(R[0])
            pivots=[]
            for j in range(n):
                i=len(pivots)
                k=next((k for k in range(i,len(R))if R[k][j]),None)
                if k is None:continue
                R[i],R[k]=R[k],R[i]
                R[i]=[x/R[i][j]for x in R[i]]
                for k in range(len(R)):
                    if k!=i and R[k][j]:
                        R[k]=[x-R[k][j]*y for x,y in zip(R[k],R[i])]
                pivots.append(j)
            basis=[]
            for j in range(n):
                if j in pivots:continue
                w=[0]*n
                w[j]=1
                for i,k in enumerate(pivots):w[k]=-R[i][j]
                basis.append(w)
            return basis

        if "four distinct points" in problem:
            assert "No three are collinear" in problem and "distinct" in text
            def forms(t):
                return [(int(x or 1),int(y or 1))for x,y in re.findall(r"(\d*)x\+(\d*)y",t)]
            first=forms(text)
            assert len(first)==2
            vertices=tuple(range(4))
            der=[p for p in permutations(vertices)if all(i!=j for i,j in enumerate(p))]
            matchings=[(vertices,*other)for other in permutations(der,3)
                       if all(len(set(col))==4 for col in zip(vertices,*other))]
            assert len(matchings)==24
            def unique(opening,action):
                linear=first+forms(opening)+forms(action)
                assert len(linear)==4 and all(a*d!=b*c for (a,b),(c,d)in combinations(linear,2))
                # Remove shared points. An unmatched point needs four distinct
                # partners. Name the partners in the first list identically.
                for maps in matchings:
                    rows=[]
                    for (s,t),perm in zip(linear,maps):
                        for i,j in enumerate(perm):
                            row=[0]*16
                            row[2*i:2*i+2]=[s,t]
                            row[8+2*j:10+2*j]=[-s,-t]
                            rows.append(row[2:]) # translate first point to zero
                    V=nullspace(rows)
                    if not V:continue
                    # Find a real collision, including the open nondegeneracy
                    # conditions, directly in the original coordinate system.
                    assert len(V)==2
                    for k in range(1,66):
                        z=[0,0]+[u+k*v for u,v in zip(*V)]
                        P,Q=[list(zip(z[h:h+8:2],z[h+1:h+8:2]))for h in (0,8)]
                        if len(set(P+Q))<8:continue
                        if any((a-e)*(d-f)==(c-e)*(b-f)for R in (P,Q)
                               for (a,b),(c,d),(e,f)in combinations(R,3)):continue
                        def lists(R):return [sorted(s*x+t*y for x,y in R)for s,t in linear]
                        assert lists(P)==lists(Q)
                        if all(len(set(L))==4 for L in lists(P)):return False
                    raise AssertionError("Unverified singular matching")
                return True
            return select(unique)

        if "Gaussian symmetric matrix" in problem:
            assert "size seven" in problem and "Y=I" in text and "Y=vvᵀ" in text
            assert "unit vector" in text and "orthogonal projections" in text
            indices=range(7)
            pairs=list(combinations(indices,2))
            def unique(opening,action):
                m=int(re.search(r"m=(\d+)",opening)[1])
                a,b=map(int,re.search(r"Y=(\d+)P−(\d+)\(I−P\)",action).groups())
                # In any orthonormal basis, the line tests fix pure squares.
                # Identity and all m-subsets constrain the mixed coefficients.
                # Full rank in every basis suffices by spectral diagonalization.
                M=[[1]*len(pairs)]
                for U in combinations(indices,m):
                    v=[a if i in U else -b for i in indices]
                    M.append([v[i]*v[j]for i,j in pairs])
                V=nullspace(M)
                if not V:return True
                # Verify a global quadratic perturbation, not just a kernel
                # on diagonal inputs. D=diag(1,-1,0,...,0) is traceless.
                # tr(Y)tr(DY)-tr(DY²) vanishes on I and all line tests.
                trace=m*a-(7-m)*b
                assert trace==a-b
                assert all(t*t==trace*t+a*b for t in (a,-b))
                # Thus Y²=trace*Y+abI on the whole orbit. At E1+E3
                # the perturbation equals 1. Its Frobenius quadratic norm
                # is at most sqrt(14)+1<8, so a 1/8 perturbation of I is SPD.
                D=[1,-1,0,0,0,0,0]
                w=[D[i]+D[j]for i,j in pairs]
                assert w[pairs.index((0,2))]==1 and all(sum(x*y for x,y in zip(r,w))==0 for r in M)
                assert 14<7**2
                return False
            return select(unique)

        if "invariant graph" in problem:
            assert "u′=−u²(1−u)" in text and "u_0=1/(2πn)" in text
            assert "−2u(1−u)(d−f(u))+(1−u)g(u)(d−f(u))²" in text
            assert "g(u)=sin(1/u)+2u−cu³" in text
            # For z=d−f(u), (u²/z)' in u is exactly g. At the threshold
            # the first zero at u>0 matters, even if it is only a tangency.
            # Compute the boundary terms of ∫_t^∞ sin(v)v^-2 dv with four
            # integrations by parts. The final tail is bounded by 24 t^-5.
            terms={}
            sin=True
            coefficient=1
            for power in range(2,6):
                terms[power]=coefficient if sin else -coefficient
                coefficient*=(-power if sin else power)
                sin=not sin
            assert abs(coefficient)==120
            A,B,C=(terms[j]for j in (2,3,4))
            def valid(opening,action):
                c=int(re.search(r"c=(\d+)",opening)[1])
                q=F(c,4)
                assert A==1 and 1+A>0 and -C-q>0  # both sampled phases pass
                # The squared margin of 1-q*s² against the oscillating
                # amplitude has this s² coefficient. A positive margin is
                # uniform and dominates the O(s³) error.
                margin=-2*q-2*A*C-B**2
                # Check the converse by sampling theta=h+B/h for odd multiples
                # h of pi. This gives an interior minimum strictly below zero.
                shifted=F(A*B**2,2)-B*B-C-q
                assert margin==2*shifted and margin!=0
                verdict,=re.findall(r"includes|excludes",action)
                return (verdict=="includes")== (margin>0)
            return select(valid)

        if "orientable torus" in problem:
            assert "open disk" in problem and "each" in problem
            houses,utilities="EFGH","wxyz"
            choices={v:[] for v in houses+utilities}
            for vertex in choices:
                S=utilities if vertex in houses else houses
                for p in permutations(S[1:]):
                    order=S[0]+"".join(p)
                    choices[vertex].append({v:order[(j+1)%4]for j,v in enumerate(order)})
            fixed=[]
            clauses=re.findall(r"At (both )?([EHFGwxyz])(?: and ([EHFGwxyz]))? require ([EHFGwxyz]) adjacent to ([EHFGwxyz])",text)
            for both,u,v,x,y in clauses:
                fixed.append((u,x,y,False))
                if both:fixed.append((v,x,y,False))
            assert len(fixed)==6
            def fits(orders,side,req):
                for v,x,y,opposite in req:
                    if v not in side:continue
                    step=orders[side.index(v)]
                    if (step[step[x]]==y)!=opposite:return False
                return True
            def balanced(orders,S):
                # In an oriented quadrangulation, opposite corners of a face
                # encounter each pair of neighbors in reversed order.
                counts=Counter((x,m[x])for m in orders for x in S)
                return all(counts[x,y]==counts[y,x]for x,y in permutations(S,2))
            def candidates(side,other,req):
                return [rot for rot in product(*(choices[v]for v in side))
                        if fits(rot,side,req)and balanced(rot,other)]
            def torus(X,Y):
                step=dict(zip(houses+utilities,(*X,*Y)))
                # Trace every directed edge from a house. Each face contains
                # such a dart. All orbits must have length four.
                for u,v in product(houses,utilities):
                    a,b=u,v
                    for _ in range(4):a,b=b,step[b][a]
                    if (a,b)!=(u,v):return False
                return True
            def possible(opening,action):
                case=re.search(r"At (.), (.) is opposite (.)\.",opening).groups()
                goal=re.search(r"At (.) require (.) opposite (.)\.",action).groups()
                req=fixed+[(*case,True),(*goal,True)]
                L=candidates(houses,utilities,req)
                R=candidates(utilities,houses,req)
                assert L and R
                return any(torus(X,Y)for X,Y in product(L,R))
            return select(possible)
        raise ValueError("Unrecognized mathematical problem")
    return check(spec)


def r53_lean(spec):
    def check(a):
        import re
        from functools import lru_cache
        from fractions import Fraction as F
        from itertools import combinations, permutations, product
        text='\n'.join(a.get('history',[]))
        def nums(s):
            return tuple(map(int,re.findall(r'-?\d+',s.replace('−','-'))))
        tag=a['name']
        opts=a['options'].items()
        out=''
        for line in a['opening']:
            good=[]
            if tag=='geometricjoins':
                z,=nums(line)
                base=[('a',3,16),('b',18,2),('c',10,4),('d',1,32),('e',17,4)]
                if text:
                    data=re.findall(r'\b([abcde]):\((\d+),(\d+)\)',text)
                    assert [(i,int(w),int(t))for i,w,t in data]==base
                table={i:(w,t)for i,w,t in base+[('f',2,z)]}
                @lru_cache(None)
                def val(I):
                    p=1
                    for i in I:p*=table[i][1]
                    return F(sum(table[i][0]for i in I),len(I)),p
                @lru_cache(None)
                def join(A,B):
                    w,p=val(A);v,q=val(B);n,m=len(A),len(B)
                    # Raise both positive means and both weighted products to power mn.
                    return (p**m-q**n)*(w**(m*n)*p**m-v**(m*n)*q**n)<=0
                for k,option in opts:
                    A,B=re.findall(r'\b[a-e]\b',option)
                    assert join(A,B)
                    state=tuple(sorted((set(table)-{A,B})|{''.join(sorted(A+B))}))
                    layer={state}
                    for count in (5,4,3,2):
                        layer={tuple(sorted((set(q)-{A,B})|{''.join(sorted(A+B))}))
                               for q in layer for A,B in combinations(q,2) if join(A,B)}
                        if count>=4:assert layer
                    if layer:good.append(k)
            elif tag=='splitnorm':
                center,q=nums(line)
                assert center==16
                points={'U':(13,13,F(256,9)),'V':(19,19,F(256,9)),'W':(8,24,F(128,5))}
                if text:
                    terms=re.findall(r'([UVW])=E\((\d+),(\d+),(\d+/\d+)\)',text)
                    assert {l:(int(x),int(y),F(c))for l,x,y,c in terms}==points
                cases=((9,23,F(47)),(16,q,F(108)))
                if text:assert 'E(9,23,47) or E(16,q,108)' in text
                def val(p,x):
                    l,r,c=p
                    return abs((x-l)*(x-r))/c
                def bound(p,l,r):
                    # Product of two distances, evaluated also at the quadratic's vertex.
                    v=F(p[0]+p[1],2)
                    return max(val(p,l),val(p,r),val(p,min(r,max(l,v))))
                def certify(p,t,g,l=F(8),r=F(24),depth=10):
                    if bound(p,l,r)*bound(t,l,r)**g<1:return True
                    m=(l+r)/2
                    return depth>0 and certify(p,t,g,l,m,depth-1) and certify(p,t,g,m,r,depth-1)
                for k,option in opts:
                    p=points[option[-2]]
                    assert abs(((16-p[0])**2-38)*((16-p[1])**2-38))>=p[-1]**2
                    viable=[]
                    for t in cases:
                        impossible=any(val(p,x)>=1 and val(t,x)>=1 for x in (8,16,24))
                        possible=any(certify(p,t,g)for g in (1,2))
                        assert possible!=impossible
                        viable.append(possible)
                    assert any(viable)
                    if all(viable):
                        # Separate the feasible exponent intervals at 3/2 by exact squaring.
                        for t,u in zip(cases,(4,-8)):
                            x=16+u*(q-16)//7
                            assert val(p,x)**2*val(t,x)**3>1
                            assert (val(t,x)<1)==(t==cases[0])
                        good.append(k)
            elif tag=='gapexchange':
                r={'third':3,'fifth':5}[line.split()[2]]
                if text:assert 'ρR and L/ρ' in text and 'ten strictly increasing' in text
                def margin(g,L,R):
                    x=[0,L]
                    for u in (*g,R):x.append(x[-1]+u)
                    y=[u for i,u in enumerate(x,1)for _ in range(2 if i in (r,11-r)else 1)]
                    pairs=list(combinations(y,2))
                    return len(pairs)*sum(i*j for i,j in pairs)-sum(i for i,j in pairs)*sum(j for i,j in pairs)
                # Recover the coefficient forms via polarization of the original homogeneous
                # quadratic, including the repetitions. Zero gaps are legal for this identity.
                zero=(0,)*7
                assert margin(zero,1,0)==margin(zero,0,1)==0
                def linear(L,R):
                    ans=[]
                    for j in range(7):
                        v=[int(i==j)for i in range(7)]
                        ans.append(margin(v,L,R)-margin(v,0,0))
                    return ans
                left,right=linear(1,0),linear(0,1)
                def dot(w,g):return sum(a*b for a,b in zip(w,g))
                for k,option in opts:
                    w=nums(option);rev=w[::-1]
                    assert len(w)==7 and min(w)>0
                    # w(g) left(g) = rev(g) right(g) identically in seven variables.
                    def coef(i,j):return w[i]*left[j]-rev[i]*right[j]
                    valid=all(coef(i,j)+coef(j,i)==0 for i,j in product(range(7),repeat=2))
                    for g in [(1,)*7,(2,1,1,1,1,1,1)]:
                        z=F(dot(w,g),dot(rev,g))
                        assert (margin(g,z,1/z)==margin(g,1,1))==(valid or g[0]==1)
                    if valid:good.append(k)
            elif tag=='roundingmargins':
                t,=nums(line)
                raw=[[6,12,24,6],[15+3*t,13-3*t,16,4],[15-3*t,15+3*t,6,12],[12,8,2,26]]
                if text:
                    grid=text.split('by 12 to obtain F.\n')[1].splitlines()[:4]
                    def entry(z):
                        z=z.replace('−','-')
                        if 'θ' not in z:return int(z)
                        h,j=re.fullmatch(r'(\d+)([+-]\d+)θ',z).groups()
                        return int(h)+int(j)*t
                    assert [[entry(z)for z in r.split()]for r in grid]==raw
                assert all(sum(r)==48 for r in [*raw,*zip(*raw)])
                cells=[[tuple([0]+[p for p in (1,2,4)if b<=12*p<=3*b])for b in r]for r in raw]
                def lines(row):return [v for v in product(*row)if sum(v)==4]
                R=list(map(lines,cells))
                C=list(map(lines,zip(*cells)))
                for k,option in opts:
                    f=nums(option)
                    assert f in R[0]
                    H=[tuple(sum(z) for z in zip(f,*rows))for rows in product(*R[1:])]
                    assert all(any(a[j]==4 for a in H)for j in range(4))
                    # A full column assignment with the given top row and one other row constrained.
                    T=[[v for v in row if v[0]==m]for row,m in zip(C,f)]
                    assert all(any(sum(v[i]for v in cols)==4 for cols in product(*T)) for i in (1,2,3))
                    if (4,)*4 in H:good.append(k)
            else:raise KeyError(tag)
            assert len(good)==1
            out+=good[0]
        assert len(out)==len(set(out))==2
        return out
    return check(spec)


def r53_leanb(spec):
    def check(a):
        import re
        from fractions import Fraction as F
        from itertools import combinations
        text='\n'.join(a.get('history',[]))
        def nums(s):
            return tuple(map(int,re.findall(r'-?\d+',s.replace('−','-'))))
        tag=a['name']
        opts=a['options'].items()
        out=''
        for line in a['opening']:
            good=[]
            if tag=='boundarymodes':
                e,=nums(line)
                if text:
                    assert '(Z−a/b)(Z−ab)(Z²−ahZ+a²h²)' in text and '4−m' in text
                    assert 'b=64' in text and 'h=1 and h=b^e' in text and 'ρ^(−j) f_j' in text
                plans=[]
                for h in (F(1),F(64)**e):
                    # Normalize out a. Roots have arguments 0,0,+π/3,−π/3.
                    roots=[(F(1,64),0),(F(64),0),(h,1),(h,-1)]
                    assert len(set(roots))==4
                    coefficients=[F(1)]
                    for factor in [[-F(1,64),1],[-64,1],[h*h,-h,1]]:
                        expanded=[F(0)]*(len(coefficients)+len(factor)-1)
                        for j,v in enumerate(coefficients):
                            for i,w in enumerate(factor):expanded[i+j]+=v*w
                        coefficients=expanded
                    assert all(coefficients)
                    levels=sorted(set(r for r,t in roots))
                    assert F(9,8)**4<2
                    stable=set()
                    for low,high in zip(levels,levels[1:]):
                        # Consecutive moduli certify the gap estimate with geometric mean weight.
                        assert high>=64*low
                        d=sum(r<=low for r,t in roots)
                        # Here all exponents are integers and base 64 is a square.
                        from math import isqrt
                        rho=F(isqrt((low*high).numerator),isqrt((low*high).denominator))
                        assert rho*rho==low*high
                        scaled=[abs(v)*rho**i for i,v in enumerate(coefficients)]
                        assert 2*scaled[d]>sum(scaled)
                        stable.add(d)
                    for m in range(1,4):
                        if m in stable:continue
                        # At a level use the tent mode. In every open region, more decaying
                        # modes than prescribed values at one end give the homogeneous obstruction.
                        for d in {0,4}|stable:
                            assert d>m or 4-d>4-m
                    assert len(stable)==2
                    plans.append(stable)
                for k,s in opts:
                    m,n=nums(s)
                    assert m+n==4 and any(m in v for v in plans)
                    if all(m in v for v in plans):good.append(k)
            elif tag=='phaseclock':
                u,=nums(line)
                if text:
                    assert '12/a_n − 2A log(a_n) − B' in text and 'O(a_n²)' in text
                    assert '4/(p+q)' in text and '(2,10) and (u,u+4)' in text
                branches=[(2,10),(u,u+4)]
                valid=[set()for _ in branches]
                for k,s in opts:
                    A,B=nums(s)
                    fits=[]
                    for j,(p,q) in enumerate(branches):
                        # First-order coefficients after the constant terms cancel.
                        def defect(c):
                            assert c>0 and 12*F(c,2)==6*c
                            return -12*F(c*c,12)+2*A*F(c,2)-B
                        d=-defect(p)
                        if d==defect(q):
                            assert defect(p)+d==defect(q)-d==0 and d
                            fits.append(d)
                            valid[j].add(k)
                        else:
                            # The sum of the two coefficients is independent of the correction.
                            assert defect(p)+defect(q)!=0 and F(4,p+q)>0
                    assert fits
                    if len(fits)==2:
                        assert fits[0]!=fits[1]
                        good.append(k)
                assert all(len(v)==2 for v in valid)
            elif tag=='cycleproduct':
                h,=nums(line)
                r=(h,14,17,35-h,19,18)
                b=(13,11,17,14,11,11)
                if text:
                    assert '(h,14,17,35−h,19,18)' in text and '(13,11,17,14,11,11)' in text
                    assert 'a_v=20/w_v' in text and '{b_i,r_(i+1)}' in text
                assert min(r+b)>10 and max(r+b)<20 and (sum(r),sum(b))==(103,77)
                j=range(6)
                delta=F(sum(r)-sum(b),2)
                assert delta==13
                for k,s in opts:
                    x,y=(i-1 for i in nums(s))
                    assert 0<=x<y<6
                    z=[r[i]-delta*(i in (x,y)) for i in j]
                    assert min(z)>0 and sum(z)==sum(b)
                    assert all(z[i]<=b[i-1]+b[i] and b[i]<=z[i]+z[(i+1)%6] for i in j)
                    # Solve for all edge weights as affine functions of the first.
                    t=[0]
                    for i in range(1,6):
                        t.append(t[-1]+z[i]-b[i-1])
                    low,high=-min(t),min(b[i]-t[i] for i in j)
                    if low<=high:
                        f=[v+low for v in t]
                        g=[b[i]-f[i] for i in j]
                        assert min(f+g)>=0 and all(f[i]+g[i-1]==z[i] for i in j)
                        good.append(k)
                    else:
                        # Verify a specific finite, positive counterexample using exact products.
                        witnesses=[]
                        for L in (2,3):
                            for start in j:
                                R=[int((i-start)%6<L) for i in j]
                                if R[x]+R[y]>0:continue
                                B=[-max(R[i],R[(i+1)%6]) for i in j]
                                assert max(R[i]+B[i] for i in j)<=0 and max(R[i]+B[i-1] for i in j)<=0
                                if sum(m*v for m,v in zip(r+b,R+B))!=2:continue
                                ratio=F(1)
                                for m,v in zip(r+b,R+B):
                                    factor=1+F(m*v,2000)
                                    assert factor>0
                                    ratio*=factor
                                assert ratio>1
                                witnesses.append(start)
                        assert witnesses
            elif tag=='slackprofiles':
                h,=nums(line)
                if text:
                    assert '24−h  5+h   4+h   3+h   7−h   8−h   9−h   h' in text
                    assert '(2u_i+v_i)/3' in text and 'F=(∏_i u_i v_i) Q' in text and '(v_z,v_b,v_e)' in text
                cols=('000','100','010','001','110','101','011','111')
                cap=dict(zip(cols,[24-h,5+h,4+h,3+h,7-h,8-h,9-h,h]))
                assert min(cap.values())>0 and sum(cap.values())==60
                assert [sum(v for c,v in cap.items() if c[i]=='1')for i in range(3)]==[20]*3
                def realize(target):
                    # All weights in units of 1/60. Orthant isolation precludes negative mass.
                    # For each tested triple derive the required mass of z=1 and first leaf=1
                    # by solving for the third bit's marginal after sign propagation.
                    need={}
                    for i,sgn in target.items():
                        def aux_mass(q):
                            counts={(0,0):20+q,(0,1):20-q,(1,0):20-q,(1,1):q}
                            return sum(m for (z,x),m in counts.items() if (-1)**(3+z+x+1)==sgn)
                        slope=aux_mass(1)-aux_mass(0)
                        assert slope!=0
                        need[i]=F(20-aux_mass(0),slope)
                    assert all(q in (0,10)for q in need.values())
                    mixed=[i for i,q in need.items() if q==10]
                    assert len(mixed)<=1
                    # z=1 cannot use any column having a one in a zero-intersection position.
                    # At most one further position is restricted, so these bins are exhaustive.
                    take={c:F(0)for c in cap}
                    for bit,total in ([(0,10),(1,10)] if mixed else [(0,20)]):
                        eligible=[c for c in cap if all(int(c[i])==(bit if q else 0)for i,q in need.items())]
                        if sum(cap[c]for c in eligible)<total:return False
                        for c in eligible:
                            w=min(F(total),cap[c])
                            take[c]+=w
                            total-=w
                        assert total==0
                    # Construct actual terms. Untested third bits can be chosen with
                    # marginal 1/3 independently. No proposal here leaves over one untested.
                    sums=[F(0)]*7
                    for c,m in cap.items():
                        x=tuple(map(int,c))
                        subtotal=0
                        for z,w in enumerate([m-take[c],take[c]]):
                            assert w>=0
                            for free,p in [(0,F(2,3)),(1,F(1,3))]:
                                y=tuple(int((-1)**(3+z+x[i])!=target[i]) if i in target else free for i in range(3))
                                bits=(z,)+x+y
                                for i,v in target.items():assert (-1)**(3+z+x[i]+y[i])==v
                                for i,t in enumerate(bits):sums[i]+=w*p*t
                                subtotal+=w*p
                        assert subtotal==m
                    assert sums==[20]*7
                    return True
                for k,s in opts:
                    signs=[1 if v=='+' else -1 for v in re.findall('[+−]',s)]
                    assert len(signs)==3
                    assert all(realize({i:signs[i]for i in pair})for pair in combinations(range(3),2))
                    if realize(dict(enumerate(signs))):good.append(k)
            else:raise KeyError(tag)
            assert len(good)==1
            out+=good[0]
        assert len(out)==len(set(out))==2
        return out
    return check(spec)


def r53_leanc(spec):
    def check(a):
        import re
        from fractions import Fraction as F
        from itertools import combinations, permutations, product
        text='\n'.join(a.get('history',[]))
        def nums(s):
            return tuple(map(int,re.findall(r'-?\d+',s.replace('−','-'))))
        tag=a['name']
        opts=a['options'].items()
        out=''
        for line in a['opening']:
            good=[]
            if tag=='commonplane':
                h,=nums(line)
                if text:assert 'X(−2,−1,h)' in text and 'X(−1,0,−1)' in text and 'X(0,1,−3)' in text
                base=[(-2,-1,h),(-1,0,-1),(0,1,-3)]
                def det(m):
                    if not m:return 1
                    return sum((-1)**j*x*det([r[:j]+r[j+1:]for r in m[1:]])
                               for j,x in enumerate(m[0])if x)
                def solve(m,y):
                    d=det(m)
                    assert d
                    w=[F(det([r[:j]+[v]+r[j+1:]for r,v in zip(m,y)]),d)for j in range(len(y))]
                    assert [sum(u*v for u,v in zip(r,w))for r in m]==y
                    return w
                for k,s in opts:
                    choice=nums(s)
                    assert len(choice)==3
                    rows=base+[choice]
                    # Every triple has a symmetric solution. Every full system
                    # also has an unambiguous unrestricted graph.
                    for sub in combinations(rows,3):
                        solve([[1,p+q,p*q]for p,q,r in sub],[r for p,q,r in sub])
                    a,b,c,d=solve([[1,p,q,p*q]for p,q,r in rows],[r for p,q,r in rows])
                    A,B,D=solve([[1,p+q,p*q]for p,q,r in base],[r for p,q,r in base])
                    p,q,r=choice
                    assert (b==c)==(A+(p+q)*B+p*q*D==r)
                    if b==c:good.append(k)
            elif tag=='twistedslots':
                h,=nums(line)
                if text:
                    assert 'p=(9,6,10,12), q=(40,60,36,30)' in text and 'D_K∘D_N=W_h' in text
                    assert 'D_L=W_2, D_M=W_3' in text and 'F(x⋆F(y))=F(x)⋆T(y)' in text
                labels='KLMN'
                p=dict(zip(labels,[9,6,10,12]))
                q=dict(zip(labels,[40,60,36,30]))
                assert all(p[i]*q[i]==360 for i in labels)
                for k,s in opts:
                    a0,b0,c0,d0=re.findall('[KLMN]',s)
                    assert sorted([a0,b0,c0,d0])==list(labels)
                    finite=set()
                    for (i,j),(l,m) in product(permutations([a0,b0]),permutations([c0,d0])):
                        u={'L':F(2),'M':F(3)}
                        for x,y in ((i,j),(l,m)):
                            if x in u and y in u:
                                if u[x]*u[y]!=p[x]:break
                            elif x in u:u[y]=p[x]/u[x]
                            elif y in u:u[x]=p[x]/u[y]
                            else:u[x],u[y]=F(1),F(p[x])
                        else:
                            for x,y in ((i,j),(l,m)):
                                w=(u[x],u[y],p[y]/u[y],q[y]/u[x])
                                assert min(w)>0
                                assert [w[j0]*w[(j0+1)%4]for j0 in range(4)]==[p[x],p[y],q[x],q[y]]
                            finite.add(u['K']*u['N'])
                    assert len(finite)>=2
                    if h in finite:good.append(k)
            elif tag=='wordimages':
                reverse='J(xy)=J(y)J(x)' in line
                assert reverse or 'J(xy)=J(x)J(y)'in line
                if text:
                    assert 'J(xy) x J(xy)' in text and 'J(a J(b)) c J(J(d) e)' in text
                    assert 'finite nonempty' in text and 'onto M×M' in text
                def pair(x,y,args,mul,j):
                    a,b,c,d,e=(x if name=='x' else y for name in args)
                    u=j(mul(x,y))
                    return mul(mul(u,x),u),mul(mul(j(mul(a,j(b))),c),j(mul(j(d),e)))
                # Compute literal word factors in the free semigroup with involution.
                def star(w):
                    return tuple((i,1-s)for i,s in (w[::-1] if reverse else w))
                def mul(x,y):return (x[0],y[1])
                def j(t):return t[::-1] if reverse else t
                band=list(product(range(2),repeat=2 if reverse else 1))
                if not reverse:band=[(v[0],0) for v in band]
                assert not any(all(mul(x,z)==mul(z,x)==x for x in band) for z in band)
                for x,y in product(band,repeat=2):
                    assert j(j(x))==x and mul(x,y)in band
                    assert j(mul(x,y))==(mul(j(y),j(x)) if reverse else mul(j(x),j(y)))
                for k,s in opts:
                    args=re.search(r'V\(([xy,]+)\)',s)[1].split(',')
                    assert len(args)==5
                    # All hypotheses are realized on a seven-element matrix group.
                    assert len({pair(x,y,args,lambda i,l:(i+l)%7,lambda i:i)
                                for x,y in product(range(7),repeat=2)})==49
                    u,w=pair((('x',0),),(('y',0),),args,lambda r,t:r+t,star)
                    if reverse:
                        # Inverting either output preserves the ability to hit arbitrary
                        # targets. Shared initial factors force a full right ideal.
                        force=any(v[0]==z[0]for v in [u,star(u)]for z in [w,star(w)])
                    else:
                        force=u[0]==w[0] and u[-1]==w[-1]
                    size=len({pair(x,y,args,mul,j)for x,y in product(band,repeat=2)})
                    assert force==(size<len(band)**2)
                    if force:good.append(k)
            elif tag=='orbitextension':
                h,=nums(line)
                if text:
                    assert '8a' in text and '3b+2c+2d' in text and '2b+hc+(5−h)d' in text
                    assert 'ℤ(2b+2c+2d)' in text and 'δ=2a' in text and 'four cycles of each' in text
                generators=((3,2,2),(2,h,5-h))
                possible=[set(),set()]
                # On an invariant four-cycle, an origin can be moved by t.
                # r-2t is the reflected image of the new zero. This works
                # exactly for equal parities. The full quotient has 16 fixed
                # points of each of the two neighboring reflections.
                for r,s in product(range(4),repeat=2):
                    assert any((r-2*t-s)%4==0 for t in range(4))==(r%2==s%2)
                for k,s in opts:
                    mod=nums(s)
                    assert sorted(mod)==[2,2,4]
                    for j,v in enumerate(generators):
                        group={tuple((2*u+w*c)%d for c,d in zip(v,mod))for u,w in product(range(2),range(4))}
                        marked={(n,)+t for n in range(8)for t in group}
                        assert len(marked)==32
                        def shift(x,i):return ((x[0]+2*i)%8,)+x[1:]
                        def refl(x,d):return ((d-x[0])%8,)+tuple(-c%m for c,m in zip(x[1:],mod))
                        works=True
                        zero=[]
                        for d in (0,2):
                            types=[]
                            for x in sorted(marked):
                                if x[0]>1:continue
                                y=refl(x,d)
                                assert y in marked
                                cycle=[shift(x,i)for i in range(4)]
                                assert all(refl(z,d)==shift(y,-i)for i,z in enumerate(cycle))
                                if y not in cycle:continue
                                r=cycle.index(y)
                                types.append(r%2)
                                if x==(0,0,0,0):zero.append(r%2)
                            assert len(types)==8 or len(types)==4
                            assert types.count(0)==types.count(1)
                            if len(types)!=8:works=False
                        assert zero==[0,1]
                        if works:possible[j].add(k)
                assert all(len(t)==2 for t in possible)
                good.extend(possible[0]&possible[1])
            else:raise KeyError(tag)
            assert len(good)==1
            out+=good[0]
        assert len(out)==len(set(out))==2
        return out
    return check(spec)


def r53_leand(spec):
    def check(a):
        import re
        from functools import lru_cache
        from fractions import Fraction as F
        from itertools import combinations, permutations, product
        text='\n'.join(a.get('history',[]))
        def nums(s):
            return tuple(map(int,re.findall(r'-?\d+',s.replace('−','-'))))
        tag=a['name']
        opts=a['options'].items()
        out=''
        for line in a['opening']:
            good=[]
            if tag=='rotatedmoments':
                from math import gcd,lcm
                h,=nums(line)
                if text:
                    assert '2+cos(2πr(x−s))' in text and '(1,h/60)' in text and '(k,√2)' in text
                d=F(2*h,60).denominator
                assert d==30//gcd(30,h)
                for k,s in opts:
                    v,=nums(s)
                    # For a surviving sine at m, the last phase is never a half-integer
                    # multiple of a turn. Only the divisibility conditions repeat.
                    def remains(m):return F(2*m*h,60).denominator==1 and m%v!=0
                    period=lcm(d,v)
                    assert not remains(period)
                    residues=[m for m in range(1,period+1)if remains(m)]
                    if residues:
                        assert residues[0]==d and d%v
                    else:
                        assert d%v==0
                        good.append(k)
            elif tag=='chainreflection':
                h,=nums(line)
                if text:
                    assert 'KT=h J T K' in text and 'λ_j=exp(π i j/4)' in text
                    assert 'P=(4,4,2,2),   Q=(3,3,3,3),   R=(4,3,3,2)' in text
                blocks=dict(P=(4,4,2,2),Q=(3,3,3,3),R=(4,3,3,2))
                for L in blocks.values():
                    assert [sum(min(d,r)for d in L)for r in [1,2,4]]==[4,8,12]
                # KT=h i TK means K N maps the predecessor to h i times
                # the next image coefficient. Choose coefficients (h i)^(-j).
                for j in range(1,4):
                    assert (h*1j)**(1-j)==h*1j*(h*1j)**(-j)
                for k,s in opts:
                    ids=re.findall(r'\b[PQR]\b',s)
                    assert sorted(ids)==list('PPPPQQRR')
                    ok=True
                    for j,v in enumerate(ids):
                        target=(-j-2*h)%8
                        assert (-target-2*h)%8==j
                        if target!=j:
                            ok &= blocks[v]==blocks[ids[target]]
                        else:
                            L=blocks[v]
                            for r in range(1,5):
                                primitive=sum(min(d,r)-max(min(d,r-1),min(d,r+1)-1)for d in L)
                                assert primitive==L.count(r)
                                ok &= primitive%2==0
                    if ok:good.append(k)
            elif tag=='twosidedmaxima':
                h,=nums(line)
                left='.+++..+++'
                if text:
                    left=re.search(r'ending row is \[([+.]+)\]',text)[1]
                    assert 'sum 16+h' in text and '2 and 6' in text and 'sum 36' in text
                n=len(left)
                def witness(x,y,target):
                    # Arc (i,j,c) encodes S_j<=S_i+c, where all prefixes are integers.
                    edges=[(0,n,0),(n,0,0),(0,4,target),(4,0,-target)]
                    for i in range(n):edges.extend([(i,i+1,2),(i+1,i,2)])
                    for mask,rev in ((x,False),(y[::-1],True)):
                        b=0
                        for j,t in enumerate(mask,1):
                            i,l,c=(j,b,-1) if t=='+' else (b,j,0)
                            edges.append((n-l,n-i,c) if rev else (i,l,c))
                            if t!='+':b=j
                    d=[0]*(n+1)
                    for _ in range(n+1):
                        changed=False
                        for i,j,c in edges:
                            if d[j]>d[i]+c:d[j]=d[i]+c;changed=True
                        if not changed:break
                    else:return False
                    v=[4+d[i+1]-d[i]for i in range(n)]
                    assert min(v)>=2 and max(v)<=6 and sum(v)==36 and sum(v[:4])==16+target
                    def row(w):
                        return ''.join('+'if any(sum(w[j:i])>4*(i-j)for j in range(i))else '.'
                                       for i in range(1,n+1))
                    assert (not x or row(v)==x) and row(v[::-1])[::-1]==y
                    return True
                for k,s in opts:
                    right=re.search(r'\[([+.]+)\]',s)[1]
                    assert len(right)==n and right.count('+')==left.count('+')==6
                    assert witness('',right,h) and witness(left,right,0)
                    if witness(left,right,h):good.append(k)
            elif tag=='diagonalstream':
                h,=nums(line)
                digits=re.search(r'repeat the period (\d+)',text)[1] if text else '011020112011122102'
                n=len(digits)
                def row(i,g):return [(i+d)%n for d in range(g-1,g+2)]
                if 'current phase |' in text:
                    for i in range(n):
                        cols=[' '.join(f'{j:02d}({digits[j]})'for j in row(i,g))for g in (6,8)]
                        assert f'{i:02d} | {cols[0]} | {cols[1]}' in text
                def dest(i,v):return {j for j in row(i,h)if digits[j]!=v}
                # Noncausal sanity check. All finite words admit some entire path,
                # hence so does each infinite word by finite branching.
                def offline(i):
                    todo=[frozenset({i})]
                    done=set(todo)
                    while todo:
                        states=todo.pop()
                        for v in '012':
                            nxt=frozenset(j for s0 in states for j in dest(s0,v))
                            if not nxt:return False
                            if nxt not in done:done.add(nxt);todo.append(nxt)
                    return True
                S=set(range(n))
                rounds=[S]
                while True:
                    nxt={i for i in S if all(dest(i,v)&S for v in '012')}
                    if nxt==S:break
                    rounds.append(nxt);S=nxt
                for k,s in opts:
                    i=nums(s)[-1]
                    assert i in rounds[3] and offline(i)
                    if i in S:
                        assert not set.intersection(*(dest(i,v)&S for v in '012'))
                        good.append(k)
            elif tag=='reciprocalfit':
                h,=nums(line)
                if text:
                    assert '((1+2t)e + h(1−3t)e*)²' in text and '⟨t(G−c)⟩=0' in text
                    assert 's=t/(1+q t²)' in text and 'w=u+p s v' in text
                # For e=v+d the other point has e=v-d, even when the two
                # arguments coincide. Keep the parity sign separate from t.
                # L and R are the coefficients of d² and 2vd after averaging.
                def metric(t):
                    L=R=F(0)
                    for z,sign in ((t,1),(-t,-1)):
                        x,y=1+2*z,h*(1-3*z)
                        L+=F(1+(x-y)**2,2)
                        R+=F(sign*(1+(x+y)*(x-y)),2)
                    return L,R
                # L is even quadratic and R is odd linear. Recover and then
                # cross-check their coefficients inside the angle interval.
                a,r0=metric(0)
                assert r0==0
                t0=F(1,20)
                l0,r1=metric(t0)
                b,c=(l0-a)/t0**2,r1/t0
                assert a>0 and b>0
                for t in (-t0,F(1,50),F(-1,50),F(1,100),F(-1,100)):
                    assert metric(t)==(a+b*t*t,c*t)
                for k,s in opts:
                    p,q=nums(s)
                    assert q>0
                    if q*a!=b:
                        # The two constraint representers are nonproportional.
                        assert a/l0!=1/(1+q*t0*t0)
                    elif p*a!=c:
                        # On the even input t² their difference is a nonzero multiple
                        # of s t² modulo span{s}, since t² ranges over an interval.
                        assert p!=F(c,a)
                    else:good.append(k)
            elif tag=='secantbranches':
                h,=nums(line)
                r=h+3
                if text:
                    assert '3D_(r−1)−2D_r ≤ δ²' in text and '3D_(r+1)−2D_r ≥ −δ²' in text
                    assert 'r=h+3' in text and '(pD_1+qD_9)/8' in text
                valid=[set(),set()]
                for k,s in opts:
                    p,q=nums(s)
                    assert p+q==8 and p*q>0
                    c=F(p+9*q,8)
                    # Error bounds in units of δ², including the error in the sign test.
                    base=1+F(p+81*q,48)
                    for j,sgn in enumerate((1,-1)):
                        t=r-sgn
                        a=sgn*(r-c)
                        b=-sgn*(3*t-2*r-c)
                        assert a*b
                        # Two lower bounds a v >= -E1 and b v >= -E2
                        if a*b<0:
                            V=max((base+F(r*r,6))/abs(a),(base+1+F(3*t*t+2*r*r,6))/abs(b))
                            U=base+abs(c)*V
                            assert U>0 and V>0
                            valid[j].add(k)
                        else:
                            # The quadratic -ct+t²/δ has these exact secants at every scale.
                            D=lambda i:i-c
                            assert p*D(1)+q*D(9)==0 and sgn*D(r)>0
                            assert sgn*(3*D(t)-2*D(r))<=0 and c+2>0
                assert all(len(v)==2 for v in valid)
                good.extend(valid[0]&valid[1])
            else:raise KeyError(tag)
            assert len(good)==1
            out+=good[0]
        assert len(out)==len(set(out))==2
        return out
    return check(spec)


def r53_paper(spec):
    def check(spec):
        from itertools import permutations, combinations, product
        from functools import lru_cache
        from fractions import Fraction as Q
        from re import fullmatch, findall
        from collections import Counter
        tag=spec['name']
        menu=spec['options']
        found=[]
        def winner(ok):
            (one,)=ok
            found.append(one)
        if tag=='splitlaw':
            def values(s):
                return list(map(int,findall(r'[0-9]+',s)))
            caps=values(spec['history'][0].split('(')[1].split(')')[0])
            assert len(caps)==13 and sum(caps)==18
            for t in spec['opening']:
                left=values(t)
                assert len(left)==12 and 6 not in left and sum(left)==72
                valid=[]
                for k,v in menu.items():
                    row=values(v)
                    assert len(set(row))==len(row)==6 and sum(row)==36 and sum(j*j for j in row)==292
                    rem=[a-int(i in row)for i,a in enumerate(caps)]
                    assert min(rem)>=0 and sum(rem)==len(left)
                    gap=[sum(a*max(0,i-h)for i,a in enumerate(rem))-sum(max(0,x-h)for x in left)
                         for h in range(13)]
                    if min(gap)<0:
                        assert [w for w in gap if w<0]==[-1]
                        continue
                    # Produce an exact positive witness by drawing from the nearest bracketing sites.
                    rem=list(map(Q,rem))
                    for x,m in sorted(Counter(left).items()):
                        send=[Q(0)]*13
                        while sum(send)<m:
                            i=max(i for i,a in enumerate(rem) if i<=x and a)
                            j=min(j for j,a in enumerate(rem) if j>=x and a)
                            n=m-sum(send)
                            if i==j:
                                h=min(n,rem[i])
                                rem[i]-=h
                                send[i]+=h
                            else:
                                h=min(rem[i]/(j-x),rem[j]/(x-i),n/(j-i))
                                for a,b in [(i,h*(j-x)),(j,h*(x-i))]:
                                    rem[a]-=b
                                    send[a]+=b
                        assert sum(send)==m and sum(i*h for i,h in enumerate(send))==m*x and min(send)>=0
                    assert not any(rem)
                    valid.append(k)
                winner(valid)
        elif tag=='signpass':
            # First column (1,0), the rest s_j (x_j,1), distinct real x_j. Acyclicity is exact.
            def edges(text):
                return {tuple(map(int,e))for e in findall(r"\b[1-8][1-8]\b",text)}
            boundary=edges(spec["history"][0].split("notation these are ")[1])
            assert len(boundary)==8 and (1,8) in boundary and (1,2) in boundary
            reports={k:edges(v)for k,v in menu.items()}
            assert len({tuple(sorted(i for e in h for i in e))for h in reports.values()})==1
            def bad(pairs):
                for sig in product((1,-1),repeat=5):
                    if -1 not in sig: continue
                    s=(0,0,1)+sig+(1,)
                    if any(i==1 and s[j]<0 for i,j in pairs):continue
                    # A directed edge x -> y imposes the strict order x before y.
                    E={(i,j)if s[i]==s[j] else (j,i) for i,j in pairs if i!=1}
                    order=[]
                    while len(order)<7:
                        cand=set(range(2,9))-set(order)-{j for i,j in E if i not in order}
                        if not cand:break
                        order.append(min(cand))
                    if len(order)==7:
                        V=[(1,0)]+[(s[i]*(4-order.index(i)),s[i])for i in range(2,9)]
                        p={(i,j):a*d-b*c for i,(a,b) in enumerate(V,1) for j,(c,d) in enumerate(V,1) if i<j}
                        assert all(p.values()) and min(p.values())<0 and min(p[e]for e in pairs)>0
                        return True
                return False
            for t in spec['opening']:
                key=tuple(map(int,fullmatch(r"We have additionally proved p_([1-8][1-8])>0\.",t)[1]))
                winner(k for k,E in reports.items()if not bad(boundary|E|{key}))
        elif tag=='turnaverages':
            # Independent polynomial identity on X^9 = +/-1, no complex rounding.
            def norm_coefficients(v,m,sign):
                c=list(map(int,findall(r"-?\d+",v.replace("−","-"))))
                assert Counter(c)=={1:6,-1:3,0:9} and len(c)==18
                p=[-9]+[0]*(m-1)
                for i,a in enumerate(c):
                    for j,b in enumerate(c):
                        q,r=divmod(i-j,m)
                        p[r]+=a*b*(sign if q%2 else 1)
                return p
            assert all(not any(norm_coefficients(v,6,1))for v in menu.values())
            for t in spec["opening"]:
                s=fullmatch(r"The imposed symmetry is f\(−z\)=(−?)f\(z\)\.",t)[1]
                winner(k for k,v in menu.items() if not any(norm_coefficients(v,9,-1 if s else 1)))
        elif tag=='coverorder':
            xy=[(int(a),int(b)) for a,b in findall(r'\((\d+),(\d+)\)',spec['history'][0])]
            assert len(xy)==len(set(xy))==10
            I=frozenset(range(len(xy)))
            # Independent set-partition search. Reject a class as soon as it spans any mark.
            @lru_cache(None)
            def avoid(S,M):
                if len(S)<2:return True
                i,j=sorted(S)[:2]
                a,b=xy[i]
                c,d=xy[j]
                def line(k):
                    x,y=xy[k]
                    return ((c-a)*(y-b)-(d-b)*(x-a))%11==0
                return all(line(k)for k in S) and not any(line(k)for k in M)
            @lru_cache(None)
            def viable(M):
                def assign(todo,cells):
                    if not todo:return True
                    i=min(todo)
                    for j in range(min(3,len(cells)+1)):
                        L=(cells[j]if j<len(cells) else frozenset())|{i}
                        if avoid(L,M) and assign(todo-{i},cells[:j]+[L]+cells[j+1:]):return True
                    return False
                return assign(I-M,[])
            for t in spec['opening']:
                target=int(fullmatch(r'The target is form (\d+)\.',t)[1])
                valid=[]
                for k,v in menu.items():
                    i=int(fullmatch(r'Mark form (\d+)\.',v)[1])
                    assert i!=target and viable(frozenset({i}))
                    after=[j for j in I-{i} if viable(frozenset({i,j}))]
                    assert len(after)==5 and target not in after
                    if any(viable(frozenset({i,j,target}))for j in after):valid.append(k)
                winner(valid)
        else:raise ValueError(tag)
        assert len(found)==2 and found[0]!=found[1]
        return ''.join(found)
    return check(spec)


def r53_paperb(spec):
    def check(spec):
        from itertools import permutations, combinations, product
        from functools import lru_cache
        from fractions import Fraction as Q
        from re import fullmatch, findall
        from collections import Counter
        tag=spec['name']
        menu=spec['options']
        found=[]
        def winner(ok):
            (one,)=ok
            found.append(one)
        if tag=='viewslope':
            vectors=[(int(i),int(j))for i,j in findall(r'\((\d+),(\d+)\)',spec['history'][0])]
            assert len(set(vectors))==len(vectors)==16
            def rank(T):
                # Exact elimination on observed function values instead of jump rows.
                pivot={}
                for row in T:
                    v=list(map(Q,row))
                    for i in range(len(v)):
                        x=v[i]
                        if not x:continue
                        if i in pivot:
                            v=[a-x*b for a,b in zip(v,pivot[i])]
                            continue
                        pivot[i]=[a/x for a in v]
                        break
                return len(pivot)
            def vals(u,v):
                xx=[u*x+v*y for x,y in vectors]
                # The breakpoints are integral. On the tails equality follows from two more samples.
                return [[abs(y+t)for y in xx]for t in range(-max(xx)-2,-min(xx)+3)]
            bases=vals(1,0)+vals(0,1)
            def build(v):
                p,q=[int(t.replace("−","-"))for t in fullmatch(r'Record the view \(([+−]\d+),([+−]\d+)\)\.',v).groups()]
                assert sorted(Counter(p*x+q*y for x,y in vectors).values())==[1]*4+[2]*6
                return bases+vals(p,q)
            block={k:build(v)for k,v in menu.items()}
            assert all(rank(T)==15 for T in block.values())
            for t in spec['opening']:
                i=ord(fullmatch(r'An independent calibration gives the exact weight of facet pair ([A-P])\.',t)[1])-65
                winner(k for k,T in block.items() if rank(T+[[int(j==i) for j in range(16)]])==16)
        elif tag=='lastfixtures':
            # Combine exact partial score vectors from opposite halves of the missing games.
            fixed=[tuple(map(int,z))for z in findall(r"\((\d),(\d)\)",spec["history"][0])]
            V=range(9)
            rem=[(i,j) for i,j in combinations(V,2)if (i,j)!=(0,2) and (i,j)not in fixed and (j,i) not in fixed]
            assert len(rem)==24 and len(fixed)==11
            def outcomes(seq):
                return {tuple(w.count(i)for i in V)for w in product(*seq)}
            a,b=outcomes(rem[:12]),outcomes(rem[12:])
            for t in spec['opening']:
                x=int(fullmatch(r'In the disputed game between 0 and 2 the winner was ([02])\.',t)[1])
                past=[sum(i==u for u,v in fixed)+int(i==x)for i in V]
                good=[]
                for k,v in menu.items():
                    s=list(map(int,findall(r'\d+',v)))
                    assert sorted(s)==[1,2,4,4,4,5,5,5,6]
                    need=[s[i]-past[i]for i in V]
                    for U in combinations(V,2):
                        common=sum(all(z in U for z in e)for e in rem)
                        total=sum(any(z in U for z in e)for e in rem)
                        assert common<=sum(need[i]for i in U)<=total
                    assert all(0<=need[i]<=sum(i in e for e in rem) for i in V)
                    if any(tuple(h-r for h,r in zip(need,p))in b for p in a):good.append(k)
                winner(good)
        elif tag=='listminor':
            E=findall(r'\b([a-f])([a-f])\b',spec['problem'].split('edges ')[1].split('.')[0])
            assert len(E)==len(set(E))==9
            tuples=lambda t:[tuple(map(int,j)) for j in findall(r'\((\d),(\d),(\d)\)',t)]
            (base,)=tuples(spec['history'][0])
            assert 'length 3' in spec['history'][0]
            signed=Counter()
            support=set()
            for b in product(range(2),repeat=len(E)):
                seq=[e[i] for e,i in zip(E,b)]
                a=tuple(seq.count(x) for x in 'abcdef')
                signed[a]+=(-1)**sum(b)
                support.add(a)
            for t in spec['opening']:
                (other,)=tuples(t)
                good=[];seen=[]
                for k,ch in menu.items():
                    (prefix,)=tuples(ch)
                    assert max(prefix)<3 and sum(prefix)==5
                    stages=[]
                    for goal in base,other:
                        pool={a for a in support if a[:3]==prefix and all(i<j for i,j in zip(a[3:],goal))}
                        assert pool
                        stages.append({a for a in pool if signed[a]})
                    assert any(stages) and not stages[0]&stages[1]
                    if all(stages):good.append(k)
                    seen.append(tuple(map(bool,stages)))
                assert len(set(seen))==3
                winner(good)

        elif tag=='pairedatoms':
            first,second=map(Q,findall(r'\d+/\d+',spec['history'][0]))
            fail=Counter()
            for line in spec['opening']:
                s=Q(line.split()[-1][:-1])
                ms=[Q(1),first,second,s]
                good=[]
                for k,ch in menu.items():
                    limit,r=map(Q,findall(r'\d+/\d+',ch));t=r*r
                    feasible=[]
                    for j in [0,1]:
                        denominator=second-(j+t)*first+j*t
                        if not denominator:continue
                        u=(s-(j+t)*second+j*t*first)/denominator
                        if u in (j,t)or not 0<=u<=1:continue
                        # Exact Lagrange weights and a primal probability witness.
                        nodes=[j,t,u]
                        def mass(x,a,b):
                            return (second-(a+b)*first+a*b)/((x-a)*(x-b))
                        w=[mass(x,*[y for y in nodes if y!=x])for x in nodes]
                        if min(w)<0:continue
                        assert [sum(a*x**i for a,x in zip(w,nodes))for i in range(4)]==ms
                        # The pointwise bound is a square times a nonnegative affine factor.
                        assert 0<t<1 and (t-j)*(1-2*j)>0
                        dual=(s-(j+2*u)*second+(u*u+2*j*u)*first-j*u*u)/((t-j)*(t-u)**2)
                        assert dual==w[1]
                        feasible.append(dual)
                    assert len(set(feasible))==1
                    if feasible[0]<=limit:good.append(k)
                    else:fail[k]+=1
                winner(good)
            assert all(fail[k] for k in menu)

        else:raise ValueError(tag)
        assert len(found)==2 and found[0]!=found[1]
        return ''.join(found)
    return check(spec)


def r53_paperc(spec):
    def check(spec):
        from itertools import permutations, combinations, product
        from functools import lru_cache
        from fractions import Fraction as Q
        from re import fullmatch, findall
        from collections import Counter
        tag=spec['name']
        menu=spec['options']
        found=[]
        def winner(ok):
            (one,)=ok
            found.append(one)
        if tag=='diskchart':
            # Work over Gaussian rationals by clearing denominators in the two-point test.
            roots=[Q(x.replace('−','-')) for x in spec['history'][0].split('zeros are ')[1].split(' in')[0].split(',')]
            u,v=[Q(a) for a in findall(r'-?1/4',spec['problem'].replace('−','-'))]
            assert len(set(roots))==3 and {u,v}.isdisjoint(roots)
            def unpack(s):
                sign,num,d,a,b=fullmatch(r'f\([−]?[01]/4\)=(−?)\((\d+)/(\d+)\)·\((\d+)\+(\d+)i\)\.',s).groups()
                return tuple((-1 if sign else 1)*Q(int(k)*int(num),int(d))for k in (a,b))
            def reduced(p,x,R):
                a,b=p
                for z in R:
                    c=(1-x*z)/(x-z);a*=c;b*=c
                assert a*a+b*b<1
                return a,b
            def test(p,q,R):
                a,b=reduced(p,u,R);c,d=reduced(q,v,R)
                gap=(a-c)**2+(b-d)**2
                div=(1-a*c-b*d)**2+(a*d-b*c)**2
                return gap*((1-u*v)**2)<=div*((u-v)**2),gap
            for op in spec['opening']:
                X=unpack(op)
                elig=[];eu={}
                for k,action in menu.items():
                    Y=unpack(action)
                    assert all(test(X,Y,S)[0] for S in combinations(roots,2))
                    ok,eu[k]=test(X,Y,roots)
                    assert eu[k]<((v-u)/(1-u*v))**2
                    if ok:elig.append(k)
                winner(elig)
                assert min(eu,key=eu.get) not in elig

        elif tag=='signload':
            threshold,limit=findall(r'\d+/\d+|\d+',spec['task'])
            for t in spec['opening']:
                s=1 if 'XYZ=+1' in t else -1
                assert f'XYZ={("+" if s==1 else "−")}1' in t
                states=list(product([-1,1],repeat=5))
                states=[a for a in states if a[0]*a[1]*a[2]==s]
                assert len(states)==16
                # Walsh coordinates on {X,Y,U,V}. Only the three four-cell correlations
                # UV times X,Y,XY are free. Every conditional equality vector has sum 2.
                bits=list(product([-1,1],repeat=2))
                sets=[]
                for cells in combinations(bits,2):
                    A=[a for a in states if ((a[:2] in cells)==(a[3]==a[4]))]
                    assert len(A)==8
                    assert all(sum(z[i] for z in A)==0 for i in range(5))
                    assert all(sum(z[i]*z[j] for z in A)==0 for i,j in combinations(range(5),2))
                    sets.append(A)
                good=[]
                for k,ch in menu.items():
                    w=list(map(int,findall(r'\d+',ch)));assert len(w)==5
                    def rate(A):return Q(sum(sum(x*y for x,y in zip(z,w))>=int(threshold)for z in A),len(A))
                    assert rate(states)==Q(limit)
                    if max(map(rate,sets))<=Q(limit):good.append(k)
                winner(good)

        elif tag=='shiftportrait':
            N=int(findall(r'\d+',spec['history'][0])[0])
            m=(N-1)//2
            def rows(s):
                ans=[]
                for j,k in findall(r'b\((\d+),(\d+)\)',s):
                    j,k=map(int,(j,k))
                    r=[0]*m
                    for h in [j,k,-j-k]:
                        u=h%N
                        assert u
                        r[min(u,N-u)-1]+=1 if u<=m else -1
                    assert sum((i+1)*z for i,z in enumerate(r))%N==0
                    ans.append(r)
                return ans
            def determinant(a):
                return sum((-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])*term(a,p)
                            for p in permutations(range(m)))
            def term(a,p):
                z=1
                for i,v in enumerate(p):z*=a[i][v]
                return z
            for line in spec['opening']:
                good=[]
                for k,ch in menu.items():
                    a=rows(spec['history'][1])+rows(line)+rows(ch)
                    assert len(a)==m
                    d=abs(determinant(a))
                    assert d and d%N==0
                    # Also count distinct sign modifications, none of which is a nonzero odd-period shift.
                    h=sum(all(sum(x*y for x,y in zip(row,b))%2==0 for row in a)
                          for b in product([0,1],repeat=m))
                    assert h*N==d
                    if h==1:good.append(k)
                winner(good)

        elif tag=='slaborders':
            def pairs(text):
                v=[(int(x),int(y))for x,y in findall(r'\((\d),(\d)\)',text)]
                assert len(v)==3
                return v
            goal=Q(1,int(findall(r'1/(\d+)',spec['problem'])[0]))
            scale=int(findall(r'/(\d+)',spec['history'][1])[0])
            def feasible(E,r):
                return {ks for ks in product([2,3],repeat=3)
                        if Q(sum(r),scale)>=goal and all((1-Q(t*e[k-2],scale))/k>=goal for k,e,t in zip(ks,E,r))}
            for op in spec['opening']:
                good=[];tests=[]
                for k,ch in menu.items():
                    r=list(map(int,findall(r'\d+',ch)))
                    assert len(r)==3 and min(r)>0
                    a,b=[feasible(pairs(z),r)for z in (spec['history'][0],op)]
                    assert not a&b
                    tests.append((bool(a),bool(b)))
                    if a and b:good.append(k)
                assert set(tests)=={(True,True),(False,True),(True,False)}
                winner(good)

        else:raise ValueError(tag)
        assert len(found)==2 and found[0]!=found[1]
        return ''.join(found)
    return check(spec)


def r53_paperd(spec):
    def check(spec):
        from itertools import permutations, combinations, product
        from functools import lru_cache
        from fractions import Fraction as Q
        from re import fullmatch, findall
        from collections import Counter
        tag=spec['name']
        menu=spec['options']
        found=[]
        def winner(ok):
            (one,)=ok
            found.append(one)
        if tag=='skewinventory':
            lens=list(map(int,findall(r'\d+',spec['problem'].split('lengths ')[1])))
            skips=list(map(int,findall(r'\d+',spec['history'][0])))
            assert len(lens)==5 and len(skips)==4
            def count(shift,goal,columns,read):
                cells=[(i,t+h)for i,(t,w)in enumerate(zip(shift,lens)) for h in reversed(range(w))]
                pos={p:i for i,p in enumerate(cells)}
                def go(seq,used):
                    m=len(seq)
                    if m==len(cells):return int(tuple(used)==goal)
                    i,j=cells[m]
                    lo=seq[pos[i-1,j]]+1 if columns and (i-1,j)in pos else 0
                    hi=seq[pos[i,j+1]] if (i,j+1)in pos else len(goal)-1
                    n=0
                    for u in range(lo,hi+1):
                        if used[u]==goal[u] or (read and u>0 and used[u-1]==used[u]):continue
                        w=used[:];w[u]+=1
                        n+=go(seq+[u],w)
                    return n
                return go([],[0]*len(goal))
            for op in spec['opening']:
                x={'two columns':2,'one column':1}[fullmatch(r'The third row skips (two columns|one column) on its left\.',op)[1]]
                shift=skips[:2]+[x]+skips[2:]
                assert all(t>=u and t+w>=u+v for (t,w),(u,v)in zip(zip(shift,lens),zip(shift[1:],lens[1:])))
                good=[]
                for k,v in menu.items():
                    goal=tuple(map(int,findall(r'\d+',v)))
                    assert sum(goal)==sum(lens)
                    assert count(shift,goal,True,False) and count(shift,goal,False,True)
                    if count(shift,goal,True,True):good.append(k)
                winner(good)

        elif tag=='tracktrace':
            from math import gcd,comb
            steps=list(map(int,findall(r'\d+',spec['history'][0].split('steps are ')[1].split('.')[0])))
            N=int(findall(r'\d+',spec['history'][0].split('modulo ')[1])[0])
            w=int(findall(r'\d+',spec['history'][1])[0])
            assert len(steps)==8 and N==30
            def count(t):
                d=N//gcd(t,N)
                return comb(N//d,w//d)if w%d==0 else 0
            for op in spec['opening']:
                mate={}
                for x,y in findall(r'\b([A-H])↔([A-H])\b',op+' '+spec['history'][0]):
                    i,j=ord(x)-65,ord(y)-65
                    mate[i]=j;mate[j]=i
                assert len(mate)==len(steps)
                actual=[0]*N
                for i in range(8):
                    a,t=i,0
                    for j in range(N):
                        if a==i:actual[j]+=count(t)
                        a,t=mate[a],(t+steps[a])%N
                    assert a==i and t==0
                good=[]
                for k,v in menu.items():
                    speeds=list(map(int,findall(r'\d+',v)))
                    assert len(speeds)==4
                    predicted=[0 if j%2 else 2*sum(count(j*a)for a in speeds) for j in range(N)]
                    assert all(actual[j]==predicted[j]for j in range(N)if N//gcd(j,N)in(1,2,3,5))
                    if predicted==actual:good.append(k)
                winner(good)

        elif tag=='portmix':
            hist=spec['history']
            ports=findall(r'\b([A-H])([A-H])\b',hist[0])
            costs=list(map(int,findall(r'\d+',hist[1])))
            ua=tuple(map(int,findall(r'\d+',hist[2])))
            assert len(ports)==len(costs)==len(ua)==4 and 'resistance one' in spec['problem']
            def dot(x,y):return sum(a*b for a,b in zip(x,y))
            for op in spec['opening']:
                lo,hi=fullmatch(r'The north hub takes terminals ([A-H]) through ([A-H])\.',op).groups()
                sign=[(lo<=u<=hi)-(lo<=v<=hi)for u,v in ports]
                assert all(abs(s)==1 for s in sign)
                # Solve the five Kirchhoff equations directly, without the matrix identity in the proof.
                def power(u):
                    A=[[Q(costs[i]*(i==j)) for j in range(4)]+[Q(sign[i]),Q(x)] for i,x in enumerate(u)]
                    A.append([Q(-s) for s in sign]+[Q(1),Q(0)])
                    for j in range(5):
                        A[j]=[x/A[j][j]for x in A[j]]
                        for i in range(5):
                            if i!=j:A[i]=[x-A[i][j]*y for x,y in zip(A[i],A[j])]
                    return sum(d*row[-1]**2 for d,row in zip(costs+[1],A))
                good=[];levels=set()
                for k,v in menu.items():
                    b=tuple(map(int,findall(r'-?\d+',v)))
                    levels.add(tuple(sorted(map(abs,b))))
                    assert len(b)==4 and dot(ua,b) and sum(Q(a*c,d)for a,c,d in zip(ua,b,costs))
                    if power([a+c for a,c in zip(ua,b)])==power(ua)+power(b):good.append(k)
                assert len(levels)==1
                winner(good)
        elif tag=='tripleloss':
            from math import log
            cap=int(findall(r'\d+',spec['history'][2])[0])
            assert cap==12 and 'pairwise independent' in spec['problem']
            def entropy(rows,subset):
                counts=Counter(tuple(row[t]for t in subset)for row in rows)
                assert len(set(counts.values()))==1
                n=len(counts)
                k=round(log(n,3))
                assert n==3**k
                return k
            def calculate(rows):
                L=set(range(4))
                h=[entropy(rows,[i])for i in range(4)]
                assert all(entropy(rows,[i,j])==h[i]+h[j]for i,j in combinations(L,2))
                return [sum(h[i]for i in s)-entropy(rows,s)for s in [L]+[L-{j}for j in range(4)]]
            first=calculate([(a,b,(a+b)%3,(a+2*b)%3)for a,b in product(range(3),repeat=2)])
            for op in spec['opening']:
                j='XYZW'.index(fullmatch(r'The information between ([XYZW]) and the other three jointly is at least two thirds of the total loss\.',op)[1])
                rows=[]
                for a,b,c in product(range(3),repeat=3):
                    row=[a,b,c];row.insert(j,((a+b)%3,(a+c)%3));rows.append(row)
                T,*e=[2*x+y for x,y in zip(first,calculate(rows))]
                assert 3*e[j]==T
                good=[]
                for k,v in menu.items():
                    c=list(map(int,findall(r'\d+',v)))
                    assert len(c)==4
                    if sum(x*y for x,y in zip(c,e))>cap*T:continue
                    d=c.pop(j)
                    assert all(sum(c)>=2*x for x in c)
                    assert Q(d,3)+Q(sum(c),2)<=cap
                    good.append(k)
                winner(good)
        elif tag=='neighbourroute':
            from math import comb
            sizes=tuple(map(int,findall(r'\d+',spec['problem'])))
            assert sizes==(60,120) and 'three quarters' in spec['problem']
            requests=dict(zip(['ordinary','wide','deep'],[(int(a),int(m))for a,m in findall(r'\((\d+),(\d+)\)',spec['history'][0])]))
            assert len(requests)==3
            sides={}
            for k,v in menu.items():
                t=int(fullmatch(r'Set t=(\d+)\.',v)[1])
                for tag1,(a,m) in requests.items():
                    sides[tag1,k]={n for n,d in permutations(sizes)if n*Q(3,4)**t-comb(n,4)*Q(m-1,d)**t>a-1}
            assert all(sum(bool(sides[r,k])for k in menu)==2 for r in requests)
            for op in spec['opening']:
                case=fullmatch(r'The later request will be either ordinary or (wide|deep)\.',op)[1]
                assert not any(sides['ordinary',k]&sides[case,k] for k in menu)
                winner([k for k in menu if sides['ordinary',k] and sides[case,k]])
        elif tag=='dimerruns':
            n=6
            assert 'six by six' in spec['problem']
            required=tuple(map(int,findall(r'\d+',spec['history'][0])))
            assert len(required)==n-1
            # Fill the first remaining cell by a right or down edge. No row-mask lemma is used.
            @lru_cache(None)
            def cover(free):
                if not free:return Counter({((0,)*(n-1),(0,)*(n-1)):1})
                i=(free&-free).bit_length()-1
                r,c=divmod(i,n);out=Counter()
                for step,ix,d in [(1,c,0),(n,r,1)]:
                    if ix==n-1 or not (free>>(i+step))&1:continue
                    for t,u in cover(free^(1<<i)^(1<<(i+step))).items():
                        pat=[list(z)for z in t];pat[d][ix]+=1
                        out[tuple(map(tuple,pat))]+=u
                return out
            board=(1<<(n*n))-1
            for op in spec['opening']:
                row={'first':0,'fourth':3}[fullmatch(r'The two leftmost cells in the (first|fourth) row are paired together\.',op)[1]]
                left=cover(board^(3<<(row*n)))
                goal=(required[0]-1,)+required[1:]
                assert any(x==goal for x,y in left)
                good=[]
                for k,v in menu.items():
                    other=tuple(map(int,findall(r'\d+',v)))
                    assert len(other)==n-1 and sum(other)+sum(required)==n*n//2 and not any(x%2 for x in other)
                    assert cover(board)[required,other]>0 and any(y==other for x,y in left)
                    if left[goal,other]:good.append(k)
                winner(good)
        else:raise ValueError(tag)
        assert len(found)==2 and found[0]!=found[1]
        return ''.join(found)
    return check(spec)


def r54_aops(spec):
    """Prove the sufficient bound and construct exact counterexamples to the two other implications."""
    def check(a):
        from fractions import Fraction as F
        from itertools import product
        from re import fullmatch
        ctx='\n'.join([a.get('problem',''),*a.get('history',[])])
        if ctx.strip():
            for v in ('A=(0,0)','B=(3,5/4)','C=(−3,5/4)','P=(0,8/5)','1/2+t+u,−3t+v','|v|≤6/5'):
                assert v in ctx
        def dot(p,q):return sum(u*v for u,v in zip(p,q))
        def plus(*P):return tuple(map(sum,zip(*P)))
        def scale(p,c):return tuple(c*x for x in p)
        def diff(p,q):return plus(p,scale(q,-1))
        def norm(p):return dot(p,p)
        A,B,C=(F(0),F(0)),(F(3),F(5,4)),(F(-3),F(5,4))
        P=(F(0),F(8,5))
        # Barycentric weights for the incenter are the three opposite side lengths.
        sides=[F(6),F(13,4),F(13,4)]
        assert [norm(diff(U,V)) for U,V in [(B,C),(C,A),(A,B)]]==[t*t for t in sides]
        I=scale(plus(*(scale(V,t)for V,t in zip([A,B,C],sides))),1/sum(sides))
        D,E,H=(F(0),B[1]),scale(C,dot(I,C)/norm(C)),scale(B,dot(I,B)/norm(B))
        assert all(norm(diff(I,U))==F(9,25)for U in (D,E,H))
        def reflect(U):return diff(scale(I,2),U)
        def centroids(offset):
            L=plus(reflect(D),offset)
            return (scale(plus(diff(C,E),L,reflect(H)),F(1,3)),
                    scale(plus(diff(B,H),L,reflect(E)),F(1,3)))
        U,V=centroids(A)
        assert diff(V,U)==(2,0) and U[0]==-1
        R=F(6,5)
        slopes={key:F(fullmatch(r'Retain \|u\+\((\d+/\d+)\)v\| ≤ 6/5\.',s)[1])for key,s in a['options'].items()}
        # All three are sharp consequences on the original diamond.
        for k in slopes.values():
            assert 0<k<1 and max(abs(u+k*v) for u,v in [(R,0),(-R,0),(0,R),(0,-R)])==R
        labels=[]
        for p in a['opening']:
            t=F(fullmatch(r'The displacement parameter is t=(\d+/\d+)\.',p)[1])
            X=(F(1,2)+t)/3
            Z=U[1]-t-P[1]/2
            threshold=1-(P[1]/2)**2
            assert Z+P[1]/2>R/3
            def excess(u,v):
                left,right=centroids((F(1,2)+t+u,-3*t+v))
                x,y=X+u/3,Z+P[1]/2+v/3
                assert y>0 and left==(x-1,y) and right==(x+1,y)
                # Rebuild the circumcenter from its perpendicular bisector and one dot product.
                O=(x,(norm(left)/2-x*left[0])/y)
                assert norm(O)==norm(diff(O,left))==norm(diff(O,right))
                actual=(norm(diff(O,P))-norm(O))*y/P[1]
                assert actual==x*x-(y-P[1]/2)**2-threshold
                return actual
            passing=[]
            for lab,k in slopes.items():
                assert X+k*Z>0
                T=X+k*Z+R/3
                # Difference of squares gives an upper bound on the entire strip.
                # Achieve it by making k*x+z vanish at the positive support.
                bound=T*T/(1-k*k)-threshold
                v=3*(-k*T/(1-k*k)-Z)
                u=R-k*v
                assert abs(u+k*v)==R and 0<abs(v)<R and abs(u)+abs(v)>R
                assert excess(u,v)==bound
                probes=[excess(g-k*h,h) for g,h in product((-R,F(0),R),repeat=2) if g or h]
                assert len(probes)==8 and max(probes)<0 and max(probes)<bound
                if bound<=0:passing.append(lab)
                else:assert excess(u,v)>0
            single,=passing
            labels.append(single)
        assert len(labels)==len(set(labels))==2
        return ''.join(labels)
    return check(spec)


def r54_aopsb(spec):
    def check(a):
        """Compute the circumcenter from the perpendicular bisector using the squared height."""
        from fractions import Fraction as F
        from math import gcd
        from collections import Counter
        import re
        if 'history'in a:
            text=' '.join(a['history'])
            assert "a ≤ 20" in text and "h² = 4ab" in text and "toward the longer base" in text
        pars={k:F(re.search(r"t = (\d+/\d+)",v)[1]) for k,v in a['options'].items()}
        ans=""
        for clue in a['opening']:
            odd=int('odd' in clue)
            assert odd+int('even'in clue)==1
            shapes=[(u,v)for u in range(2,21)for v in range(1,u)if u%2==odd and gcd(u,v)==1]
            good=[]
            for k,t in pars.items():
                def radius(pair):
                    u,v=pair
                    H=4*u*v
                    I=F(v*v+H-u*u,2*H)
                    M=F(1,2)-t
                    return abs(I-M)
                values=Counter(map(radius,shapes))
                assert all(n<=2 for n in values.values())
                if len(values)==len(shapes):good.append(k)
                else:assert len(values)==len(shapes)-1
            assert len(good)==1
            ans+=good[0]
        return ans
    return check(spec)


def r54_aopsc(spec):
    """Four checks from the visible premises and actions, with rational and finite witnesses."""
    def check(a):
        from fractions import Fraction as F
        from functools import lru_cache
        from itertools import product, combinations
        from re import fullmatch
        ctx='\n'.join([a.get('problem',''),*a.get('history',[])])
        def arcs(p,s):
            if ctx.strip():assert 'AA′, AB, A′B, BB′, CC′ and CB′' in ctx
            high=fullmatch('The counterclockwise arc from A to C is (shorter|longer) than a semicircle.',p)[1]=='longer'
            pts=('A','A′','B','C','C′','B′')
            table={pts[i]+pts[j]:(i,j) for i,j in combinations(range(6),2)}
            g=[table[x]for x in ('AA′','AB','A′B','BB′','CC′','CB′',*fullmatch(r'Add (\S+) and (\S+)\.',s).groups())]
            cuts=[]
            for r in range(1,6):
                for S in combinations(range(1,6),r):
                    edges=[(i,j) for i,j in g if (i in S)!=(j in S)]
                    assert len(edges)>=2
                    if all(i<u<j<v or u<i<v<j for (i,j),(u,v)in combinations(edges,2)):
                        cuts.append((S,edges))
            assert cuts
            for S,edges in cuts:
                # Any two lifts have an ordered midpoint whose crossing edges are diameters.
                if any((i==0 and j>=3 or i>=3) if high else j<=3 for i,j in edges):continue
                for z in combinations(range(1,16),5):
                    M=(0,)+z
                    if M[3]==8 or (M[3]>8)!=high or any(M[j]-M[i]!=8 for i,j in edges):continue
                    def rec(sign):
                        R=[4*x+sign*int(i in S) for i,x in enumerate(M)]
                        assert R[0]==0 and all(x<y for x,y in zip(R,R[1:]+[64])) and (R[3]>32)==high
                        return [min(R[j]-R[i],64-R[j]+R[i])for i,j in g]
                    assert rec(1)==rec(-1)
                    return False
                raise AssertionError('Unresolved diameter placement')
            return True
        def chains(p,s):
            if ctx.strip():assert 'PX·PX*=840' in ctx and '(11,4), (6,7), (3,16)' in ctx
            h=int(fullmatch(r'The final reading of the second chain is (\d+)\.',p)[1])
            x=int(fullmatch(r'Set the reading to (\d+)\.',s)[1])
            rows=[(11,4,x),(6,7,h),(3,16,14)]
            # Squared norm of 3(O-G) in the two unit directions of angle 60 degrees.
            def test(r,t):
                b,c=F(r-t,2),F(t-r,2)
                return (b*b-b*c+c*c)*4/3
            def next_r(r,j,d):
                q=840/r if j==1 else r
                values=[q+d,q-d]
                for w in values:
                    if w>0:
                        assert test(q,w)==d*d
                        yield 840/w if j==1 else w
            def end(start,rows):
                S={start}
                for j,d in rows:
                    S={w for r in S for w in next_r(r,j,d)}
                return S
            paths=[list(enumerate(row))for row in rows]
            T=[end(F(24),q)for q in paths]
            for i in range(3):
                allowed=T[(i+1)%3]&T[(i+2)%3]
                assert allowed
                for j in range(3):
                    # After one deletion, fill either fragment from its anchored end.
                    assert end(F(24),paths[i][:j])
                    assert any(end(z,paths[i][j+1:][::-1])for z in allowed)
            return bool(set.intersection(*T))
        def mean(p,s):
            if ctx.strip():assert '(75m−17)/1000' in ctx and '1/10≤a_i≤2' in ctx
            m=F(fullmatch(r'The prescribed mean is m=(\d+/\d+)\.',p)[1])
            q,r=map(int,fullmatch(r'Use 5\+12bc ≤ 17\+\(3/5\)a\((\d+)a−(\d+)\)\.',s).groups())
            assert r*r+(40-q)**2<=1600 and (3*r)**2<4*85*3*q
            D=lambda x:85-3*r*x+3*q*x*x
            g=lambda x:5*x*x/D(x)
            K=(75*m-17)/1000
            def mix(x):
                w=(2-m)/(2-x)
                assert 0<w<1 and w*x+(1-w)*2==m
                return w*g(x)+(1-w)*g(F(2))
            assert g(m)>K and mix(F(1,10))>K
            b=(g(F(2))-K)/(2-m)
            c=K-b*m
            u,v,w=3*q*b,6*q*b-5-3*r*b+3*q*c,-85*c/2
            for x in range(4):
                assert 5*x*x-(b*x+c)*D(x)==(2-x)*(u*x*x+v*x+w)
            if u>0 and 4*u*w>v*v:return True
            assert any(mix(z)<K for z in [F(1,2),F(5,12),F(1,3)])
            return False
        def leaders(p):
            if ctx.strip():assert '(0,1,2,5,6)' in ctx and 'pairwise distinct' in ctx
            low,high=map(int,fullmatch(r'The angle ratio satisfies (\d+)<β/d<(\d+)\.',p).groups())
            qs=list(combinations(range(10),2))
            cases={}
            # W=4w, T each mark times two, U=8u. Sample each open cell.
            for W in range(4*low+1,4*high,2):
                T=[4*n+W*f for f in (0,1)for n in (0,1,2,5,6)]
                cuts=sorted({T[i]+T[j]for i,j in qs})
                for U in [2*cuts[0]-1]+[2*x+1 for x in cuts]:
                    dist=[abs(U-4*x)for x in T]
                    assert len(set(dist))==10
                    win=tuple(min(range(k,k+5),key=dist.__getitem__)for k in [0,5])
                    row=tuple((i,j) for i,j in qs if dist[i]<dist[j])
                    assert cases.setdefault(row,win)==win
            masks={q:sum(1<<i for i,row in enumerate(cases)if q in row)for q in qs}
            labels=[sum(1<<i for i,t in enumerate(cases.values())if t==w)for w in set(cases.values())]
            full=(1<<len(cases))-1
            def count(S):return sum(bool(W&S)for W in labels)
            tests=set(masks.values())-{0,full}
            @lru_cache(None)
            def can(S,h):
                if count(S)<=1:return True
                if count(S)>2**h:return False
                return any(can(S&T,h-1) and can(S&~T,h-1)for T in tests if S&T and S&~T)
            ans=[]
            for key,s in a['options'].items():
                x,y=fullmatch(r'Compare L([₀-₄]) with R([₀-₄])\.',s).groups()
                M=masks[ord(x)-ord('₀'),5+ord(y)-ord('₀')]
                sides=[M,full^M]
                assert all(1<count(z)<=8 and can(z,4)for z in sides)
                if all(can(z,3)for z in sides):ans.append(key)
            can.cache_clear()
            return ans
        out=[]
        for p in a['opening']:
            if p.startswith('The angle ratio'):wins=leaders(p)
            else:
                method,=[fn for stem,fn in [('The counterclockwise',arcs),('The final reading',chains),('The prescribed',mean)] if p.startswith(stem)]
                wins=[key for key,s in a['options'].items()if method(p,s)]
            label,=wins
            out.append(label)
        assert len(set(out))==len(out)==2
        return ''.join(out)
    return check(spec)


def r54_aopsd(spec):
    """Use only the visible opening and propositions, with exact algebraic and geometric checks."""
    def check(a):
        from fractions import Fraction as F
        from itertools import product,combinations_with_replacement
        from math import isqrt
        from re import fullmatch
        ctx='\n'.join([a.get('problem',''),*a.get('history',[])])
        def midpoint(p,s):
            if ctx.strip():assert 'pairwise different' in ctx and 'αβγ=α+β+γ' in ctx
            Q=F(2,3)*F(fullmatch(r'The sum of the recorded powers is ([0-9/]+)\.',p)[1])
            c=int(fullmatch(r'Keep S₄−(\d+)S₂\.',s)[1])
            T=3+Q
            # t,u are translations of the two centered triples; use R=t(T-t²).
            def moment(t):
                r=t*(T-t*t)
                return 3*t**4+12*t*t*Q+12*t*r+2*Q*Q-c*(3*t*t+2*Q)
            for t,u in product(range(5),repeat=2):
                S=t*t+u*u
                assert moment(t)-moment(u)==(t*t-u*u)*(-9*S+24*Q+36-3*c)
            # With S=T+H the moment difference can vanish only here.
            H=F(5*Q+3-c,3)
            assert -9*(T+H)+24*Q+36-3*c==0
            if not 2*T<3*H<3*T:return True
            R2=H*H*(T-H)
            if 27*R2>=4*Q**3:return True
            # Exact witness t,u=(sqrt(T+3H) -/+ sqrt(T-H))/2.
            # The centered polynomial z³-Qz-R has three distinct real roots.
            A,B=T+3*H,T-H
            assert A>B>0 and A>9*B and (A-B)/4==H
            assert (A+B)/2-H==T and R2>0 and 4*Q**3-27*R2>0
            return False
        def intercept(p,options):
            if ctx.strip():assert 'B=(52,0)' in ctx and 'D=(0,39)' in ctx and 'Exactly four' in ctx
            target=int(fullmatch(r'The sum of the six signed differences AP−AQ must be (\d+)\.',p)[1])
            d2=52**2+39**2
            data=[]
            for x in range(1,isqrt(d2)):
                y=isqrt(d2-x*x)
                if x*x+y*y!=d2:continue
                # C on the BD semicircle opposite A, checked directly.
                X=F(52*x*x+39*x*y,d2)
                Y=F(39*y*y+52*x*y,d2)
                assert X>0 and Y>0 and 39*X+52*Y>52*39
                assert (X-52)**2+Y*Y==y*y and X*X+(Y-39)**2==x*x
                data.append((int(x>y),x-y,F(x*y,2)))
            sums={tuple(map(sum,zip(*Z)))for Z in combinations_with_replacement(data,6)}
            feasible=[z for x,y,z in sums if (x,y)==(4,target)]
            ans=[]
            for key,s in options.items():
                area=int(fullmatch(r'Take K=(\d+)\.',s)[1])
                assert min(feasible)<area<max(feasible)
                assert any(x==4 and z==area for x,y,z in sums)
                assert any(y==target and z==area for x,y,z in sums)
                if area in feasible:ans.append(key)
            return ans
        def sector(p,s):
            if ctx.strip():assert 'tan α=2/3' in ctx and 'tan β=3/4' in ctx and 'sin²h=108/325' in ctx
            lower,upper=map(F,fullmatch(r'The parameter satisfies −(\d+/\d+) ≤ tan t ≤ (\d+/\d+)\.',p).groups())
            lo,hi=-lower,upper
            i,j=['⁰¹²³⁴'.index(z)for z in fullmatch(r'Use J([²³⁴])L([²³⁴])=1\.',s).groups()]
            A,B,H=F(2,3),F(3,4),F(108,325)
            sq=lambda y:y*y/(1+y*y)
            # J,L from the two products of cosines shifted by h.
            def f(x):
                u=(1-A*x)**2/((1+A*A)*(1+x*x))-H
                v=(1+B*x)**2/((1+B*B)*(1+x*x))-H
                assert u>0 and v>0
                return (u/sq(B))**i*(v/sq(A))**j
            assert 1-sq(A)-H==sq(B) and f(F(0))==1
            assert 0<lower<A and 0<upper<B and A*upper<1 and B*lower<1
            # cos(alpha+t),cos(beta-t) are positive and monotone on this interval;
            # f is a product of positive sinusoids and strictly log concave in t.
            slope=j*2*B/((1+B*B)*sq(A))-i*2*A/((1+A*A)*sq(B))
            assert slope
            up,down=(hi,lo) if slope>0 else (lo,hi)
            assert f(down)<1
            if f(up)>1:return True
            # Opposite signs on a subinterval separated from 0 certify a second root.
            assert f(up)<1 and f(up/16)>1
            return False
        def mirrors(p,s):
            if ctx.strip():assert 'ℓ₆₀ and ℓ₇₉' in ctx and 'six new lemmas' in ctx and 'four along' in ctx
            m=int(fullmatch(r'The other period is m=(\d+)\.',p)[1])
            j,i=['₀₁₂₃₄'.index(x) for x in fullmatch(r'Reflect ℓ([₀₁₄]) across ℓ([₀₁₄])\.',s).groups()]
            H={0,1,4}
            def new(K):return {2*y-x for y,x in product(K,repeat=2)}-K
            start=2*i-j
            assert i in H and j in H and start in new(H)
            H.add(start)
            def reach(K,n,steps):
                J={v%n for v in K}
                missing={60%n,79%n}-J
                if not missing:return True
                if len(missing)>steps:return False
                return any(reach(J|{v},n,steps-1)for v in {w%n for w in new(J)}-J)
            # Each case needs four transports, so at least two must be shared.
            # More sharing can be split into two identical continuations after transport two.
            valid=[]
            for n in (31,m):
                assert not reach(H,n,2)
                possible={v for v in new(H)if reach(H|{v},n,2)}
                assert possible
                valid.append(possible)
            return bool(set.intersection(*valid))
        labels=[]
        for p in a['opening']:
            if p.startswith('The sum of the six'):winners=intercept(p,a['options'])
            else:
                rule,=[f for stem,f in [('The sum of the recorded',midpoint),('The parameter',sector),('The other period',mirrors)] if p.startswith(stem)]
                winners=[key for key,s in a['options'].items()if rule(p,s)]
            single,=winners
            labels.append(single)
        assert len(set(labels))==len(labels)==2
        return ''.join(labels)
    return check(spec)


def r54_aopse(spec):
    """Exact checks of the two moving arcs, Cauchy losses, triangular walks, and Jensen propagation."""
    def check(a):
        from itertools import combinations,product
        from math import comb
        from fractions import Fraction as F
        from re import fullmatch
        ctx='\n'.join([a.get('problem',''),*a.get('history',[])])
        def probes(p,s):
            if ctx.strip():assert 'h₁=h₂=1' in ctx and '1, −4, 3' in ctx and 'u+1/10' in ctx
            u=F(fullmatch(r'The lower endpoint of the moving window is u=(\d+/\d+)\.',p)[1])
            a,b=map(int,fullmatch(r'Record (\d+)AB²\+(\d+)AC²\.',s).groups())
            def distance(x,j):return ((x-j)**2+4)/((x*x+1)*(1+j*j))
            reading=lambda x:a*distance(x,1)+b*distance(x,-4)
            d,e=34*a+19*b,8*b-17*a
            c=F(e,d)
            lo,hi=-F(1),-F(3,4)
            v=u+F(1,10)
            for x in (lo,hi,u,v):
                assert reading(x)==F(a,2)+F(b,17)+(d+e*x)/(17*(1+x*x))
            # A mixed collision requires c=(x+y)/(1-xy), increasing in x and y.
            ratio=lambda x,y:(x+y)/(1-x*y)
            assert 0<u<v<1 and ratio(hi,hi)<c<0
            if not ratio(lo,u)<=c<=ratio(hi,v):return True
            for x in (lo,hi,(c-u)/(1+c*u),(c-v)/(1+c*v)):
                y=(c-x)/(1+c*x)
                if lo<=x<=hi and u<=y<=v:
                    assert reading(x)==reading(y) and x!=y
                    return False
            raise AssertionError('missing mixed pair')
        def deficit(p,w):
            if ctx.strip():assert 'x=1+t' in ctx and 'y=1−t' in ctx and 'z=−s' in ctx and '≤8/3' in ctx
            s=F(fullmatch(r'Fix s=(\d+/\d+)\.',p)[1])
            k=F(fullmatch(r'Use k=([0-9/]+)\.',w)[1])
            a=1-s
            q=a/(2+s)
            assert 0<q<a<1
            def poly(r):
                d=(a+r)*(1+k*k*r)-2*k*(2+s)*r
                e=1+s*s-r
                f=(a*a-r)**2
                assert min(d,e,f)>0
                return 16*d*e*f+3*a*a*(4*e*f+2*d*f-d*e*f-8*(a*a+r)*d*e)
            bad=[]
            for i in range(21):
                t=q*i/20
                x,y,z=1+t,1-t,-s
                U,V=x*x+y*z,y*y+x*z
                L=2/(y+z)**2+2/(x+z)**2+2/(x+y)**2
                exact=1/U+1/V
                lower=4/(U*(1-k*t)**2+V*(1+k*t)**2)
                lim=1/(z*z+x*y)+F(8,3)/(a*a)
                assert min(U,V)>0 and exact>=lower and exact+lim>=L
                assert (lower+lim>=L)==(poly(t*t)>=0)
                if lower+lim<L:bad.append(i)
            assert 0 not in bad and 20 not in bad
            if bad:return False
            # Degree at most five. Exact interpolation on each quarter, then Bernstein form.
            for j in range(4):
                C=[F(0)]*6
                for i in range(6):
                    w=[poly(q*q*(j+F(i,5))/4)]
                    for l in range(6):
                        if i!=l:w=[(5*x-l*y)/(i-l)for x,y in zip([0]+w,w+[0])]
                    C=[x+y for x,y in zip(C,w)]
                B=[sum(C[i]*F(comb(h,i),comb(5,i))for i in range(h+1))for h in range(6)]
                assert min(B)>F(27,10000)
            return True
        def walk(p,w):
            if ctx.strip():assert 'twelve-sided' in ctx and '60° left or right' in ctx
            turn=int(fullmatch(r'The turn immediately after side (\d+) must be to the right\.',p)[1])
            word=fullmatch(r'Use ([EF]{12})\.',w)[1]
            step=((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1))
            solutions=[]
            partial=set()
            for rights in combinations(range(1,13),3):
                h=x=y=0
                seen=set()
                for i,letter in enumerate(word,1):
                    u,v=step[h%6]
                    for j in range(3 if letter=='E' else 2):
                        seen.add((x,y))
                        x+=u
                        y+=v
                    h+=1-2*(i in rights)
                assert h==6
                simple=len(seen)==30
                if x==y==0:
                    assert simple
                    solutions.append(rights)
                elif simple and (x,y) not in seen and turn in rights:
                    partial.add((x==0,y==0))
            assert len(solutions)==2
            if any(turn in z for z in solutions):return True
            assert {(True,False),(False,True)}<=partial
            return False
        def jensen(p,w):
            if ctx.strip():assert '12,14,16,17' in ctx and 'available pairs' in ctx and 'eight' in ctx
            extra=fullmatch(r'The additional pair is (\d\d)\.',p)[1]
            G=set('12 14 16 17 25 28 34 35 37 38 46 48 57 58 67 78'.split())|{extra}
            def enumerate_pairs(S):
                if not S:
                    yield frozenset()
                    return
                i=min(S)
                for j in S-{i}:
                    if i+j in G:
                        for other in enumerate_pairs(S-{i,j}):yield other|{i+j}
            V=set('12345678')
            M=list(enumerate_pairs(V))
            first=frozenset(fullmatch(r'Pair ([\d, ]+)\.',w)[1].split(', '))
            assert first in M and len(M)==16
            def layer(S,m):
                D={}
                for i,j in m:D[i]=D[j]=S[i]|S[j]
                return D
            L=layer({i:{i}for i in V},first)
            count=[]
            for second in M:
                S=layer(L,second)
                if min(map(len,S.values()))<4:continue
                count.append(max(sum(row==V for row in layer(S,end).values())for end in M))
            # A missed doubling cannot be repaired in three rounds with fan-in two.
            assert len(count)>=5 and set(count)<={4,8} and 4 in count
            return 8 in count
        labels=[]
        for p in a['opening']:
            rule,=[f for prefix,f in [('The lower',probes),('Fix s=',deficit),('The turn',walk),('The additional',jensen)]if p.startswith(prefix)]
            winner,=[key for key,s in a['options'].items()if rule(p,s)]
            labels.append(winner)
        assert len(set(labels))==len(labels)==2
        return ''.join(labels)
    return check(spec)


def r54_aopsf(spec):
    """Verify tangent-cycle feasibility, both reading inverses, reachable balances and support bounds."""
    def check(a):
        from fractions import Fraction as F
        from itertools import combinations
        from re import fullmatch
        ctx='\n'.join([a.get('problem',''),*a.get('history',[])])
        def tangents(p,s):
            if ctx.strip():assert '(9,−18)' in ctx and '(4,−8)' in ctx and 'v₅=u₁' in ctx
            r=int(fullmatch(r'In triangle 2 the prescribed point is \(5,−(\d+)\)\.',p)[1])
            k=int(fullmatch(r'Use P=\(3,−(\d+)\)\.',s)[1])
            maps=[(9,18),(5,r),(8,8),(4,8),(3,k)]
            def apply(M,u):
                p,q=M
                assert (1-q)*(p*p+q*q)<0 and u>0
                v=(p*u+p*p+q*q-q)/(p+q*u)
                assert p*p+q*q==p*(v-u)+q*(u*v+1)
                return v
            def chain(u):
                for M in maps:
                    u=apply(M,u)
                    yield u
            def delta(u):return list(chain(u))[-1]-u
            for i in range(5):
                lo,hi=F(2),F(6)
                for M in maps[i+1:]+maps[:i]:
                    lo,hi=max(F(2),apply(M,hi)),min(F(6),apply(M,lo))
                    assert lo<=hi
            lo,hi=F(1),F(10)
            assert delta(lo)>0>delta(hi)
            for _ in range(16):
                mid=(lo+hi)/2
                if delta(mid)>0:lo=mid
                else:hi=mid
            lo=F(int(lo*100),100)
            hi=lo+F(1,100)
            assert delta(lo)>0>delta(hi)
            pairs=[sorted(z)for z in zip([lo,*chain(lo)],[hi,*chain(hi)])]
            if all(2<=u<=v<=6 for u,v in pairs):return True
            assert any(6<u or v<2 for u,v in pairs)
            return False
        def readings(p,s):
            if ctx.strip():assert 'x,z≥1/10' in ctx and 'U+2V+W' in ctx and 'equilateral' in ctx
            slope=int(bool(fullmatch(r'The remaining restriction is 6y ≥ 1(\+x−z)?\.',p)[1]))
            n,m=map(int,fullmatch(r'Record (\d+)U\+(\d+)V\.',s).groups())
            K=F(m,n),-F(1),2-F(m,n)
            assert m==n+1 and sum(K)==1
            H=lambda x:(1+sum(z*z for z in x))/2-sum(z*k for z,k in zip(x,K))
            low=F(1,10)
            b1=(1+slope*(2*low-1))/(6-slope)
            b2=(1+slope*(1-2*low))/(6+slope)
            T=[(low,b1,1-low-b1),(1-low-b2,b2,low),(low,1-2*low,low)]
            # The unconstrained minimizer K violates y>0. Project onto each edge.
            lo=1
            for A,B in combinations(T,2):
                d=[b-a for a,b in zip(A,B)]
                t=sum((k-b)*z for k,b,z in zip(K,A,d))/sum(z*z for z in d)
                v=min(F(1),max(F(0),t))
                assert min(H(A),H(B),H([(a+b)/2 for a,b in zip(A,B)]))>0
                lo=min(lo,H([a+v*z for a,z in zip(A,d)]))
            if lo>0:return True
            def valid(P):
                x,y,z=P
                return sum(P)==1 and min(x,z)>=low and 6*y>=1+slope*(x-z)
            def both(P):
                x,y,z=P
                g=x*y+y*z+z*x
                q=[v/g for v in P]
                u,v,w=q
                assert u*v+v*w+w*u==u+v+w
                return u+2*v+w,n*u+m*v
            # Find a rational collision; restrict search to points just inside the varying edge.
            for den in range(6,70):
                for i in range(1,den):
                    j=(den+slope*(2*i-den))//(6-slope)+1
                    X=[F(t,den)for t in (i,j,den-i-j)]
                    if not valid(X):continue
                    r=H(X)/(1+F(1,n*n))
                    Y=[(a+r*b)/(1+r)for a,b in zip(X,K)]
                    if X!=Y and valid(Y):
                        assert both(X)==both(Y)
                        return False
            raise AssertionError('missing inverse witness')
        def balances(p,s):
            if ctx.strip():assert 'v=p−4' in ctx and '10,4,0,0,−4,−10' in ctx
            lo,hi=map(int,fullmatch(r'The range is (\d+)≤p≤(\d+)\.',p).groups())
            i,j,h=fullmatch(r'Balance ([A-F]),([A-F]) with shift (\d+)\.',s).groups()
            i,j,h=ord(i)-65,ord(j)-65,int(h)
            terms=[(4,15),(-4,-15),(4,-15),(-4,15),(6,0),(-6,0)]
            for v in (lo-4,hi-4):
                D=[a*v+b for a,b in terms]
                assert D[i]-D[j]>=h>0
            terms[i]=(terms[i][0],terms[i][1]-h)
            terms[j]=(terms[j][0],terms[j][1]+h)
            # Between crossings all sorted prefix sums are affine.
            knots=set(range(lo-4,hi-3))
            for (a,b),(c,d) in combinations(terms,2):
                if a!=c and lo-4<F(d-b,a-c)<hi-4:knots.add(F(d-b,a-c))
            goal=[10,4,0,0,-4,-10]
            def reaches(v):
                X=sorted([a*v+b for a,b in terms],reverse=True)
                assert sum(X)==sum(goal)
                if any(sum(X[:z])<sum(goal[:z]) for z in range(1,6)):return False
                # Construct a sequence by extracting the next argument via a bracketing pair.
                for y in goal[:-1]:
                    l=next(t for t in range(len(X)-1)if X[t]>=y>=X[t+1])
                    X=X[:l]+[X[l]+X[l+1]-y]+X[l+2:]
                assert X==goal[-1:]
                return True
            assert all(reaches(v)for v in range(lo-4,hi-3))
            failures=[v for v in knots if not reaches(v)]
            if not failures:return True
            assert any(not reaches(F(2*m+1,2))for m in range(lo-4,hi-4))
            return False
        def strips(p,s):
            if ctx.strip():assert 'O=(1,0)' in ctx and '(t,1)' in ctx and 'XP≤1/2' in ctx
            lo,hi=map(int,fullmatch(r'The chord parameter satisfies (\d+)≤t≤(\d+)\.',p).groups())
            a,b,c,r=map(int,fullmatch(r'Keep (\d+)x²\+(\d+)xy\+(\d+)y²≤(\d+)\.',s).groups())
            b=F(b,2)
            d=a*c-b*b
            assert min(a,c)>5 and (a-5)*(c-5)>b*b and a<=4*r and (4*r-a)*(4*r-c)>=b*b
            assert min(a,c)>=r
            Q=lambda t:d*(1+t*t)-r*(c+2*b*t+a*t*t)
            assert Q(lo)>0 and Q(hi)>0 and d-r*a>0
            t=r*b/(d-r*a)
            if not lo<t<hi or Q(t)>=0:return True
            # Support direction M^-1 (1,-t), rescaled to its ellipse boundary.
            x,y=(c+b*t)/d,(-b-a*t)/d
            h=a*x*x+2*b*x*y+c*y*y
            assert r*(x-t*y)**2>(1+t*t)*h
            return False
        labels=[]
        for p in a['opening']:
            f,=[fn for key,fn in [('In triangle',tangents),('The remaining',readings),('The range',balances),('The chord',strips)]if p.startswith(key)]
            winner,=[k for k,s in a['options'].items()if f(p,s)]
            labels.append(winner)
        assert len(set(labels))==len(labels)==2
        return ''.join(labels)
    return check(spec)


def r54_aopsg(spec):
    """Sign changes, two reflection loci, exact angle branches and joint radical-axis proofs."""
    def check(a):
        from fractions import Fraction as F
        from itertools import combinations
        from math import gcd
        from re import fullmatch
        ctx='\n'.join([a.get('problem',''),*a.get('history',[])])
        def contact(p,w):
            if ctx.strip():assert 's=25' in ctx and 'at least 5' in ctx and 'R=BP/PC' in ctx
            x=int(fullmatch(r'The tangent length s−a equals (\d+)\.',p)[1])
            h=fullmatch(r'Record R⁴\(b/c\)([¹⁷⁸]+)\.',w)[1]
            k=(F(''.join(str('⁰¹²³⁴⁵⁶⁷⁸⁹'.index(j))for j in h))-8)/4
            T=25-x
            assert min(25*x-F(T*T,4),125-x*(T-5))>0
            def derivative(y):
                z=T-y
                # Differentiate the log of the fourth root using the original ratio.
                D=1/y+1/z+(2-hnum/4)*(1/(25-y)+1/(25-z))
                ratio=F(T,50-T)*(25*x+y*z)/(y*z)
                assert D==(ratio-k)*(50-T)/((25-y)*(25-z))
                return D
            hnum=4*k+8
            lo,mid=derivative(F(5)),derivative(F(T,2))
            assert lo*mid!=0 and lo==derivative(F(T-5))
            if lo*mid>0:return True
            # The two endpoint signs are different, and the derivative has one zero on this half.
            assert lo>0>mid
            def reading(y):
                z=T-y
                return (y/z)**4*((25-y)/(25-z))**int(hnum-8)
            values=[reading(5+F(j*(T-10),200)) for j in range(101)]
            assert max(values)>max(values[0],values[-1])
            return False
        def reflections(p,w):
            if ctx.strip():assert 'p+q=−4' in ctx and 'B=(1,0)' in ctx and 'C=(0,1)' in ctx
            lo,hi=[int(t.replace('−','-'))for t in fullmatch(r'The coordinate difference must satisfy (−?\d+)≤p−q≤(−?\d+)\.',p).groups()]
            a,b,e=map(int,fullmatch(r'Use (\d+)u\+(\d+)v=(\d+)\.',w).groups())
            # Clear the two squared-distance differences. Polynomial identities
            # in t of degree at most four are checked at nine distinct arguments.
            def value(t):
                p,q=(t-4)/2,(-4-t)/2
                d=t*t+24
                u,v=(t*t+5*t+4)/d,(t*t-5*t+4)/d
                assert 5*u+(1+t)*v==1+t and (1-t)*u+5*v==1-t
                assert 2*(1-u-v)==4*p*((q-1)*u-p*v+p)/(p*p+(q-1)**2)
                assert 2*(1-u-v)==-4*q*(q*u-(p-1)*v-q)/(q*q+(p-1)**2)
                f=(a+b-e)*t*t+5*(a-b)*t+4*(a+b)-24*e
                assert f==d*(a*u+b*v-e)
                return f
            V={j:value(F(j)) for j in range(-4,5)}
            intervals=[(j,j+1)for j in range(-4,4)if V[j]*V[j+1]<0]
            assert len(intervals)==2 and min(j for j,k in intervals)<hi and max(k for j,k in intervals)>lo
            return any(lo<=j<k<=hi for j,k in intervals)
        def fan(p,w):
            if ctx.strip():assert 'sector sum' in ctx and 'C_j=cos(jα)+cos(jγ)' in ctx
            lo,hi=map(int,fullmatch(r'Both α and β are between (\d+)° and (\d+)° inclusive\.',p).groups())
            i,j=[int(''.join(str('₀₁₂₃₄₅₆₇₈₉'.index(t))for t in x))for x in fullmatch(r'Use C([₀-₉]+)=C([₀-₉]+)=0\.',w).groups()]
            assert gcd(i,j)==i%2==j%2==1 and 0<lo<hi<90
            # Equation (3) and acute alpha,beta imply gamma=180-beta.
            # Each individual odd frequency has an unequal symmetric pair about a critical point.
            assert all(any(lo<F(180*m,r)<hi for m in range(1,r))for r in (i,j))
            wrong=[]
            for r,s in [(i,j),(j,i)]:
                for m in range(1,1+r//2):
                    for n in range(1,1+s//2):
                        x,y=F(180*m,r),F(180*n,s)
                        A,B=x-y,x+y
                        if not lo<=A<B<=hi:continue
                        G,D=180-B,180-A
                        assert A+B+G+D==360 and B+G==A+D==180 and A+G!=180
                        for k in (i,j):assert k*(A-B)%360==0 or k*(A+B)%360==0
                        assert A.denominator>1 or B.denominator>1
                        wrong.append((A,B))
            return not wrong
        def axes(p,w):
            if ctx.strip():assert 'AB, AD, AH' in ctx and 'DG and EF' in ctx and 'five new lemmas' in ctx
            plus=fullmatch(r'The additional known axis is ([A-H]{2})\.',p)[1]
            start=fullmatch(r'First prove ([A-H]{2})\.',w)[1]
            V='ABCDEFGH'
            G=frozenset('AB AD AH BC BH CE CF DE EH FG GH'.split())|{plus}
            allpairs={i+j for i,j in combinations(V,2)}
            def enabled(K):
                adj={v:set()for v in V}
                for i,j in K:
                    adj[i].add(j)
                    adj[j].add(i)
                return {e for e in allpairs-K if len(adj[e[0]]&adj[e[1]])>=2}
            assert start in enabled(G)
            layer={G|{start}}
            need={'DG','EF'}
            lengths={}
            for d in range(1,7):
                for edge in need:
                    if any(edge in E for E in layer):lengths.setdefault(edge,d)
                if any(need<=E for E in layer):
                    assert d in (5,6) and max(lengths.values())<=5
                    return d<=5
                layer={E|{e} for E in layer for e in enabled(E)}
            raise AssertionError('no joint proof')
        out=[]
        for p in a['opening']:
            f,=[g for stem,g in [('The tangent',contact),('The coordinate',reflections),('Both α',fan),('The additional',axes)]if p.startswith(stem)]
            winner,=[i for i,w in a['options'].items()if f(p,w)]
            out.append(winner)
        assert len(set(out))==len(out)==2
        return ''.join(out)
    return check(spec)


def r54_aopsh(spec):
    """Proof checks using only the displayed opening and options plus the fixed mathematical setting."""
    def check(a):
        from fractions import Fraction as F
        from functools import lru_cache
        from itertools import combinations
        from re import fullmatch
        ctx='\n'.join([a.get('problem',''),*a.get('history',[])])
        def segments(p,w):
            if ctx.strip():assert 'h=1' in ctx and 'q≥d' in ctx and 'O₁O₂' in ctx
            d=F(fullmatch(r'Fix d=\|XA−XB\|/\(XA\+XB\)=(\d+/\d+)\.',p)[1])
            e,u,v=map(int,fullmatch(r'Use (\d+)q²≥d²\((\d+)−(\d+)d\)\.',w).groups())
            f=(u-v*d)/e
            a,b=1-d,1+d
            S=a*b
            assert 0<f<1 and d*d<S and S-d*d<(a+d)**2
            # b>1 is the only dangerous ordering. For p>=0, multiply height
            # differences by the positive quantities q*(b+p) or q*(b-p).
            def signs(t):
                q2=S-t*t
                bottom=(S+t)*(b+t)-d*q2
                top=(S-t)*(b+t)+d*q2
                assert bottom==b*(1+t)*(a+t)
                assert top==b*(a*(1+2*d)-d*t-t*t)==b*(q2-d*(t-a))
            for t in [F(i,10)for i in range(11)]:signs(t)
            # The lower crossing is above O2. Both miss iff q²<d*(|p|-a).
            # At the greatest |p| allowed, this is equivalent to the following test.
            q2=d*d*f
            p2=S-q2
            assert p2>0 and a+q2/d>0
            if p2<=(a+q2/d)**2:return True
            # Verified positive branch p=sqrt(p2), q=sqrt(q2), a!=p.
            assert p2>a*a and (a+q2/d)**2<p2<S
            return False
        def arc(p,w):
            if ctx.strip():assert 'K=2R(1−m²)' in ctx and '∠IMA≥π/4' in ctx and 'BN≤R' in ctx
            m=F(fullmatch(r'The fixed shape parameter is m=sin\(∠ABC/2\)=(\d+/\d+)\.',p)[1])
            a,b,e=map(int,fullmatch(r'Use \|(\d+)IB−(\d+)BN\|≥(\d+)K\.',w).groups())
            Z=1-m*m
            hi=(1-m)/4
            assert a>b>0 and e>0 and 1-hi*hi-m>hi
            assert a*(1-hi*hi-m)-b*hi>=e*Z
            # At u=(sqrt(2-m²)-m)/2 the legs agree. The other limit has X=0.
            left=(2-m*m)<=(m+F(2*e,a-b)*Z)**2
            right=b*b<=e*e*Z
            if left and right:return True
            # Actual triangles, checking X=sqrt(1-Y²)-m with rational comparisons.
            for j in range(1,1000):
                Y=F(j,1000)
                if not (Y*Y<Z and 1-Y*Y<(Y+m)**2):continue
                if (m+(b*Y+e*Z)/a)**2<=1-Y*Y:return False
                t=m+(b*Y-e*Z)/a
                if t>0 and t*t>=1-Y*Y:return False
            raise AssertionError('no triangle witness')
        def steep(p,w):
            if ctx.strip():assert 'AE AF AH AI AJ' in ctx and 'at least eight' in ctx and 'three times' in ctx
            plus=fullmatch(r'There is one additional marked pair ([A-L]{2})\.',p)[1]
            v=fullmatch(r'Split on ([A-L])\.',w)[1]
            V=frozenset('ABCDEFGHIJKL')
            E=set('AE AF AH AI AJ BF BJ CG CH CI CJ CL DE DG DJ DK FG FI FK GI GL HK IL JL KL'.split())|{plus}
            marks={i:frozenset(''.join(k for k in E if i in k))-{i}for i in V}
            @lru_cache(None)
            def closes(S,k):
                if len(S)<=k:return True
                if k<=0:return False
                i=min(S,key=lambda j:(len(S&marks[j]),j))
                R=S&marks[i]
                for m in range(len(R),-1,-1):
                    for U in combinations(sorted(R),m):
                        if all(x+y in E for x,y in combinations(U,2)) and closes(S-{i}-set(U),k-1):
                            return True
                return False
            assert len(marks[v])==5
            S=V-{v}
            assert closes(S-marks[v],3) and not closes(S,4)
            # The nonshallow branch must split again. Both children must close immediately.
            pivots=[x for x in S if closes(S-{x},4) and closes(S-{x}-marks[x],3)]
            return bool(pivots)
        def exchange(p,w):
            if ctx.strip():assert '34,h,27,57−h,24,22,6' in ctx and '(5,5,1)/11' in ctx and 'EFDCGBA' in ctx
            h=int(fullmatch(r'The side parameter is h=(\d+)\.',p)[1])
            i,j=fullmatch(r'Exchange ([A-G]) and ([A-G])\.',w).groups()
            S='ABCDEFG'
            T='EFDCGBA'
            K=dict(zip(S,[34,h,27,57-h,24,22,6]))
            assert all(0<K[y]<K[x]<80 for x,y in combinations(S,2))
            @lru_cache(None)
            def allowed(z):
                # Start at t=1/11. Compute t directly from c²(1+t)/(c²(1+t)+4(1-t)).
                u,v=1,11
                for r in z:
                    a=K[r]*(v+u)
                    u,v=a,a+80*(v-u)
                    if 2*u>=v:return False
                return True
            first=S.replace(i+j,j+i)
            assert allowed(S) and allowed(T) and allowed(first) and first!=S and T.index(j)<T.index(i)
            reached={first:1}
            stack=[first]
            while stack:
                U=stack.pop()
                for x,y in zip(U,U[1:]):
                    if K[x]<=K[y] or T.index(x)<T.index(y):continue
                    V=U.replace(x+y,y+x)
                    if V not in reached and allowed(V):
                        reached[V]=reached[U]+1
                        stack.append(V)
            assert max(reached.values())>=9
            if T not in reached:return False
            assert reached[T]==sum(T.index(x)>T.index(y)for x,y in combinations(S,2))
            return True
        out=[]
        for p in a['opening']:
            rule,=[g for key,g in [('Fix d=',segments),('The fixed',arc),('There is one',steep),('The side',exchange)]if p.startswith(key)]
            x,=[k for k,s in a['options'].items()if rule(p,s)]
            out.append(x)
        assert len(set(out))==len(out)==2
        return ''.join(out)
    return check(spec)


def r54_aopsj(spec):
    """Recompute decisions from visible openings and options and the fixed mathematics."""
    def check(a):
        from itertools import combinations, product, permutations
        from functools import lru_cache
        from re import fullmatch,findall
        from fractions import Fraction as F
        def window(p,w):
            s,t=map(int,fullmatch(r'Also assume P′\((\d+)\)=Q′\((\d+)\)\.',p).groups())
            h=int(fullmatch(r'Take the window centered at h=(\d+)\.',w)[1])
            assert s==t and h!=t
            # Tail counting leaves D(h+T)-D(h-T), so an invisible D
            # is W((x-h)^2), degree W <=3. Test the remaining freedoms.
            common=(20,24,30)
            roots=sorted({(x-h)**2 for x in common})
            def evalder(y):
                v,d=1,0
                for r in roots:v,d=v*(y-r),d*(y-r)+v
                return v,d
            y=(t-h)**2
            v,d=evalder(y)
            if d and len(roots)==3:return True
            if d:roots.append(y+F(v,d))
            assert 0<len(roots)<=3 and evalder(y)[1]==0
            assert all(evalder((x-h)**2)[0]==0 for x in common)
            D=lambda x:evalder((x-h)**2)[0]
            assert D(h+100)==D(h-100)!=0
            # The two monic septics x^7+D and x^7 cannot have identical
            # integer preimages, by consecutive crossings on the right.
            return False
        @lru_cache(None)
        def good(row):
            assert sorted(row)==list(range(1,11))
            signs=set()
            for pos in combinations(range(2,11),4):
                A=(1,)+pos
                prefix=[0]
                for i in row:prefix.append(prefix[-1]+(1 if i in A else -1))
                if max(prefix)-min(prefix)<=2:signs.add(A)
            phases=[]
            for t in [row,row[1:]+row[:1]]:
                phases.append({tuple(sorted(z)) for z in product(*zip(t[::2],t[1::2]))if 1 in z})
            assert signs==set.union(*phases)
            return signs,phases[0]
        def weave(p,w):
            def row(x):return tuple(map(int,findall(r'\d+',x)))
            rows=[tuple(range(1,11)),(1,10,2,8,5,3,6,9,4,7),row(p),row(w)]
            sets=[good(z)[0]for z in rows]
            assert all(set.intersection(*T) for T in combinations(sets,3))
            win=set.intersection(*sets)
            assert len(win)<=1 and not win&good(rows[0])[1]
            return bool(win)
        def slacks(p,w):
            h=F(fullmatch(r'Fix the center h=(\d+/\d+)\.',p)[1])
            d,j,k=map(int,fullmatch(r'Retain q\(x\)=(\d+)\+(\d+)x−(\d+)x²\.',w).groups())
            q=lambda x:d+j*x-k*x*x
            H=lambda x:(1-4*x*x)*q(x)
            G=lambda x:1-x*x
            ends=(h-2,h+2)
            assert k>0 and min(q(x)for x in ends)>0 and -5<ends[0]<-1<1<ends[1]<7
            # Realize a mass at x, with b=1. Verify the rational reduction
            # also at zero excess, separately from the positive masses.
            def excess(x):
                x=F(x)
                a=(10+2*x)/(7-x)
                u=(a-1)/(a+2)
                A=(a**5+2)/(a*a+2)-(a**3+2)/3
                B=(a**4+2)/(a+2)-(a**3+2)/3
                assert x==8*u-1 and 16*(A-2*B)*(1+2*u*u)==B*G(x)
                assert (A==B==0 if x==-1 else min(A,B)>0)
                return A,B,B/(1+2*u*u)
            for x in range(-4,7):excess(x)
            for x in ends:
                if d*G(x)-H(x)<0:
                    # Two actual pairs and positive original weights.
                    g=r=0
                    for y,m in [(x,d),(F(0),-H(x))]:
                        A,B,unit=excess(y)
                        weight=m/unit
                        assert weight>0
                        r+=weight*unit*H(y)
                        g+=weight*(A-2*B)
                    assert r==0 and g<0
                    return False
            # Global G >= scale*H. Inner interval uses the quadratic vertex,
            # middle intervals use signs, outer intervals use concavity and
            # the increase of (z-1)/(4z-1) for z>=1.
            scale=F(9,1000)
            assert scale*(d+F(j*j,4*k))<=1
            for x in ends:
                assert q(x)<=q(-1 if x<0 else 1)
                assert (x*x-1)/(4*x*x-1)<=scale*q(x)
            return True
        @lru_cache(None)
        def sweepstory(p):
            u,v=map(int,fullmatch(r'We are given (\d+)≺(\d+)\.',p).groups())
            n=12
            T=range(n)
            edges=[(10,5),(5,0),(7,0),(6,0),(6,9),(9,2),(6,8),(3,8),(1,8),(u,v)]
            # Reachability initially and after any admissible split.
            def extend(P,i,j):
                assert i!=j and not P[j]>>i&1
                succ=(1<<j)|P[j]
                return tuple(P[x]|succ if x==i or P[x]>>i&1 else P[x]for x in T)
            base=(0,)*n
            for i,j in edges:base=extend(base,i,j)
            def desc(P):
                return {i%2 for i in T if P[(i+1)%n]>>i&1}
            def compare(P):
                for i,j in combinations(T,2):
                    if P[i]>>j&1 or P[j]>>i&1:continue
                    yield (i,j),extend(P,i,j),extend(P,j,i)
            def helps(P):
                return [{ij for ij,A,B in compare(P) if k in desc(A)&desc(B)}for k in (0,1)]
            assert not desc(base) and not set.intersection(*helps(base))
            # Realize a linear extension and verify the permutation dynamics.
            def replay(P):
                order=sorted(T,key=lambda i:-bin(P[i]).count('1'))
                assert all(order.index(x)<order.index(y)for x in T for y in T if P[x]>>y&1)
                f=list(range(1,n))+[0]
                for i in order:
                    j=f[i]
                    f[i],f[j]=f[j],f[i]
                    assert f[j]==j
                live={i for i in T if f[i]!=i}
                assert len(live)<n//2 and all((i+1)%n not in live for i in live)
            return base,desc,compare,helps,replay
        def sweep(p,w):
            i,j=map(int,fullmatch(r'Split on the order of (\d+) and (\d+)\.',w).groups())
            P,desc,compare,helps,replay=sweepstory(p)
            L,R=next((A,B)for ij,A,B in compare(P)if ij==(i,j))
            possible=[]
            for V in (L,R):
                replay(V)
                assert len(desc(V))<2
                S=set.intersection(*helps(V))
                # Independent path criterion for each of the two parities.
                le=lambda i,j:i==j or V[i]>>j&1
                new=lambda x,y:{k%2 for k in range(12)if le((k+1)%12,x) and le(y,k)}
                for (x,y),A,B in compare(V):
                    assert desc(A)==desc(V)|new(x,y) and desc(B)==desc(V)|new(y,x)
                    if (x,y)in S:
                        replay(A);replay(B)
                possible.append(S)
            return all(possible)
        def decide(p):
            tests={'Also':window,'The':weave,'Fix':slacks,'We':sweep}
            f=tests[p.split()[0]]
            wins=[k for k,w in a['options'].items()if f(p,w)]
            assert len(wins)==1,(p,wins)
            return wins[0]
        out=''.join(decide(p)for p in a['opening'])
        assert len(set(out))==len(out)==2
        return out
    return check(spec)


def r54_hle(spec):
    """Offline check of strength, including a moving counterexample at equality."""


    def check(a):
        """Read only the visible statements. The displayed labels may be permuted."""
        from fractions import Fraction as F
        import re

        def need(condition, message):
            if not condition:
                raise ValueError(message)

        text = " ".join(" ".join(a["history"]).split())
        need("central circle" in a["problem"] and "supremum" in a["task"], "trace goal")
        for token in ("C^1", "|U_R|", "s=-1", "fixed center", "partial_s", "ds", r"d\theta",
                      "h^{-1}", "U_R(0", "t^p", "t>0", "V_R"):
            need(token in text, token)
        target = re.search(r"o\(R\^\{-(\d+)\}h\^\{-(\d+/\d+)\}\)", text)
        u, v = map(F, target.groups())
        amp = int(re.search(r"V_R\\\|_\\infty\\le R\^\{-(\d+)\}", text)[1])
        mass = int(re.search(r"\|V_R\|\^2\\,ds\\,d\\theta\\le R\^\{-(\d+)\}", text)[1])
        neutral = re.search(r"partial_\\theta U_R\|\^2\\,ds\\,d\\theta\\le R\^\{-(\d+)\}", text)
        entries = {}
        for key, words in a["options"].items():
            p, b = map(int, re.search(r"M_(\d+)\(U\)\\le C R\^\{-(\d+)\}", words).groups())
            # Integrate |V|^p and use Chebyshev. All three candidate bounds are valid.
            need(p >= 2 and b == mass + (p-2)*amp, "reference moment")
            entries[key] = p, b
        need(len(set(entries.values())) == len(entries) == 3, "distinct estimates")

        # For psi(t)=(1-t^2)^2 on [-1,1], check the seams, the two energy
        # integrals and a lower bound for the central half of the support.
        psi = (1, 0, -2, 0, 1)
        grad = tuple(i*psi[i] for i in range(1, len(psi)))

        def eval_poly(poly, x):
            return sum(c*x**j for j, c in enumerate(poly))

        def norm2(poly):
            return sum(F(2*x*y, i+j+1) for i, x in enumerate(poly)
                       for j, y in enumerate(poly) if (i+j) % 2 == 0)

        need(all(eval_poly(p, t) == 0 for p in (psi, grad) for t in (-1, 1)), "C1 seams")
        need(eval_poly(psi, F(1, 2)) == F(9, 16) and eval_poly(psi, 0) == 1, "trace")
        energy = norm2(psi)*norm2(grad)/16**2
        need(0 < energy < 1, "energy constant")

        def adjudicate(width):
            # h=R^-width, H=R^-alpha. A fixed center eventually misses a bump
            # centered at R^-1, even with the additional h/2 from the moving arc.
            alpha = u-v*width
            need(alpha > 0 and width > 1, "moving scale")
            # The bump has angular width h, radial width w=h H^2 and height H/16.
            radial = width+2*alpha
            need(2*alpha+width-radial == 0, "radial energy")
            if neutral:
                need(2*alpha+radial-width >= int(neutral[1]), "angular energy")
            passed = {}
            for key, (p, b) in entries.items():
                # A bounded weak p estimate yields the strong p integral
                # with at most a log loss. Radial Cauchy-Schwarz gives the
                # trace exponent q=1+p/2. Arc averaging costs h^(-1/q).
                q = 1+F(p, 2)
                need(q >= 2, "arc Holder exponent")
                sufficient = (F(b, 2)-width)/q > alpha
                # Independent obstruction from the explicit C1 product bump.
                # The weak p quantity scales like h*w*(H/16)^p from above
                # and below. Its normalized trace stays bounded below.
                obstruction = width+radial+p*alpha >= b
                need(sufficient != obstruction, "strict threshold and example disagree")
                passed[key] = sufficient
            return [k for k, ok in passed.items() if ok]

        # At the intermediate scale one bump simultaneously saturates all
        # the reference estimates, hence no big-O alone implies the little-o.
        critical = F(mass-4*amp, 2)
        need(u-v*critical == amp and not adjudicate(critical), "boundary case")
        result = []
        for premise in a["opening"]:
            width = int(re.search(r"h=R\^\{-(\d+)\}", premise)[1])
            winner, = adjudicate(width)
            result.append(winner)
        return "".join(result)
    return check(spec)


def r54_hleb(spec):
    def check(spec):
        """Fixed seats and two explicit stores. Check the continuation table from terminal outcomes."""
        import re
        from functools import lru_cache
        public=" ".join(spec['history'])
        assert '1110/0013' in public and "4" in public and "0004" in public
        rows={k:(int(x),int(y)) for k,x,y in re.findall(r"(\d{4}/\d{4})\s+\((-?\d+),\s*(-?\d+)\)",public)}
        assert len(rows)==15
        root=(1,1,1,0,0,0,0,1,3,0)
        steps=(tuple(range(9)),(5,6,7,8,9,0,1,2,3))
        def legal(b,s):
            return [j for j in range(4) if b[5*s+j]]
        def move(b,s,j):
            assert j in legal(b,s)
            seq=steps[s]
            z=list(b)
            hand=z[seq[j]]
            z[seq[j]]=0
            for i in range(hand):
                k=seq[(j+1+i)%9]
                z[k]+=1
            if k in seq[:4] and z[k]==1 and z[8-k]:
                z[seq[4]]+=z[k]+z[8-k]
                z[k]=z[8-k]=0
            assert sum(z)==sum(b)
            return tuple(z),s if k==seq[4] else 1-s
        def bank(b):
            return b[4]-b[9]
        def terminal(b):
            return not legal(b,0) or not legal(b,1)
        def finish(b,w):
            return bank(b)+w*(sum(b[:4])-sum(b[5:9]))
        def reduce_values(vals,s):
            return (min if s else max)(vals)
        @lru_cache(None)
        def deep(b,s,w):
            if terminal(b):
                return finish(b,w)
            return reduce_values([deep(*move(b,s,j),w)for j in legal(b,s)],s)
        used=set()
        def via_table(b,s,w,n):
            assert not terminal(b)
            if not n:
                seq=steps[s]
                key=''.join(str(b[t])for t in seq[:4])+'/'+''.join(str(b[t]) for t in seq[5:])
                used.add(key)
                total=bank(b)+(1-2*s)*rows[key][w]
                assert total==deep(b,s,w)
                return total
            return reduce_values([via_table(*move(b,s,j),w,n-1)for j in legal(b,s)],s)
        options={int(re.search(r"pit ([123])",v)[1])-1:k for k,v in spec['options'].items()}
        assert set(options)==set(legal(root,0))
        result=''
        for phrase in spec['opening']:
            w=int(re.fullmatch('The terminal multiplier is ([01])[.]',phrase)[1])
            vals={}
            for j in options:
                b,s=move(root,0,j)
                assert s==1 and bank(b)==0 and legal(b,s)==[2,3]
                assert [bank(move(b,s,k)[0])for k in legal(b,s)]==[0,-1]
                assert all(move(b,s,k)[1]==0 for k in legal(b,s))
                vals[j]=via_table(b,s,w,2)
            m=max(vals.values())
            assert m==deep(root,0,w) and list(vals.values()).count(m)==1
            result+=options[max(vals,key=vals.get)]
        assert used==set(rows)
        return result
    return check(spec)


def r54_hlec(spec):
    """Offline mathematical recomputation for the four paired adaptations."""
    from fractions import Fraction as Q
    from functools import lru_cache
    from itertools import combinations, permutations, product
    from math import gcd
    import re


    def unique(keys):
        key, = keys
        return key


    def check(a):
        solver = DISPATCH[a["name"]]
        hist = "\n".join(a["history"])
        assert len(a["options"]) == 3 and len(set(a["options"].values())) == 3
        return "".join(solver(x, hist, a["options"]) for x in a["opening"])


    def kernel(rows):
        A = [list(map(Q, row)) for row in rows]
        n = len(A[0])
        pivots = []
        for j in range(n):
            i = len(pivots)
            u = next((t for t in range(i, len(A)) if A[t][j]), None)
            if u is None:
                continue
            pivots.append(j)
            A[i], A[u] = A[u], A[i]
            A[i] = [x/A[i][j] for x in A[i]]
            for t,row in enumerate(A):
                if t != i and row[j]:
                    A[t] = [x-row[j]*y for x,y in zip(row,A[i])]
        for j in sorted(set(range(n))-set(pivots)):
            v = [Q(0)]*n
            v[j] = Q(1)
            for i,c in enumerate(pivots):
                v[c] = -A[i][j]
            d = 1
            for x in v:
                d = d*x.denominator//gcd(d,x.denominator)
            yield tuple(int(x*d) for x in v)


    def folded(m, s):
        key = [min((2*j-s)%(2*m), (s-2*j)%(2*m)) for j in range(11)]
        return [[int(a == t) for a in key] for t in sorted(set(key))]


    def recover(opening,hist,opts):
        assert r"\cos(\pi(2H-sI)/m)" in hist and "L(8,r)" in hist
        r = int(re.search(r"r=(-?\d+)", opening)[1])
        ok = []
        for key,text in opts.items():
            m,s = map(int,re.search(r"L\((\d+),(\d+)\)", text).groups())
            rows = folded(8,r)+folded(m,s)
            assert len(rows) == 9 and len(list(kernel(rows))) == 3
            rows += [[j**k for j in range(11)] for k in (1,3)]
            v, = kernel(rows)
            assert all(sum(x*y for x,y in zip(row,v)) == 0 for row in rows)
            rows.append([j**4 for j in range(11)])
            delta = sum(x*y for x,y in zip(rows[-1],v))
            assert bool(delta) == (not list(kernel(rows)))
            if delta:
                ok.append(key)
            else:
                p,q = ([Q(1,11)+d*Q(x,10000) for x in v] for d in (-1,1))
                assert p != q and sum(p) == sum(q) == 1
                assert all(Q(1,20) < x < Q(1,6) for x in p+q)
                assert all(sum(x*(y-z) for x,y,z in zip(row,p,q)) == 0 for row in rows)
        return unique(ok)


    @lru_cache(None)
    def balanced():
        # Independent exhaustive check. Assign all representative rows before testing sums.
        result = []
        for pick in product(permutations(range(3)), repeat=5):
            A = [None]*10
            for i,row in zip((0,2,3,4,5),pick):
                A[i] = row
                A[(1-i)%10] = tuple((-x)%3 for x in reversed(row))
            if all(len({A[(j+1)%10][0], A[(j-5)%10][1], A[(j-1)%10][2]}) == 3 for j in range(10)):
                result.append(tuple(A))
        assert len(result) == 36
        return tuple(result)


    def arrows(opening,hist,opts):
        ratio = {"1":0, r"\omega":1}[opening.split("=")[1].split("\\)")[0]]
        A = balanced()
        B = [a for a in A if (a[2][0]-a[3][1])%3 == ratio]
        assert len(B) == 12 and "1-j" in hist
        if r"r_2\ne r_5" in hist:
            B = [a for a in B if a[2][2] != a[5][2]]
        ok = []
        for key,text in opts.items():
            proposal = tuple(map(int,re.findall(r"\d",text)))
            assert len(proposal) == 3
            def matches(a,drop=None):
                return all(a[i][1] == x for i,x in zip((0,4,5),proposal) if i != drop)
            assert any(matches(a) for a in A)
            assert all(any(matches(a,i) for a in B) for i in (0,4,5))
            count = sum(matches(a) for a in B)
            assert count <= 1
            if count:
                ok.append(key)
        return unique(ok)


    def noise(opening,hist,opts):
        assert "N=M^6" in hist and "M^{-14}h" in hist
        # K=1/h=M^a. The two sums are K^-2 * sum_{k<=K} k^(p-2)
        # and sum_{K<k<N} k^(p-4). A zero relative power is inconclusive
        # until tested against the independent-band construction.
        a = 6-int(re.search(r"J=M\^(\d+)", opening)[1])
        assert 0 < a < 6
        ok = []
        for key,text in opts.items():
            p,b = map(int,re.search(r"D\((\d+),(\d+)\)",text).groups())
            assert 1 <= p <= 3 and 3*p-b == -8
            low = -2*a+max(0,a*(p-1))
            high = a*(p-3) if p < 3 else 0
            assert low == high
            gain = (-14-a)-(-b+max(low,high))
            # On odd [K/4,K/2] the counterexample variance divided by the
            # proposed mode budget scales as M^(b-14+(2-p)a).
            band = b-14+(2-p)*a
            assert gain == band
            if gain > 0:
                ok.append(key)
            else:
                assert band <= 0
                for M in (4,8):
                    K = M**a
                    kk = range(K//4+1,K//2+1,2)
                    assert len(kk) == K//8 and K < M**6
                    assert all(k%2 and K <= 4*k <= 2*K for k in kk)
                    assert all(Q(k*k,M**14) <= 4*Q(k**p,M**b) for k in kk)
                    # sin^2 >= 1/2, lambda <= 10 k^2, every counted term >= 1/(50 K^2 M^14).
                    assert len(kk)*Q(1,50*K*K*M**14) == Q(1,400*K*M**14)
        return unique(ok)


    def choices(state,req):
        n = int(req[0])
        for f in req[1:]:
            j = "WXYZ".index(f)
            if state[j] >= n:
                nxt = list(state)
                nxt[j] -= n
                yield f,tuple(nxt)


    def bookings(opening,hist,opts):
        reserved = re.search(r"flight ([WXYZ])\.",opening)[1]
        base = tuple(3-(f == reserved) for f in "WXYZ")
        last = "1W" if "Restrict the final" in hist else "1WX"
        menus = ((("1WZ","2XY","2W"),("2WY","2YZ","2X")),
                 (("1WZ","1X","2Z"),("2YZ","1Z",last)))
        assert "2XZ" in hist and all(req in hist for m in menus for z in m for req in z)
        ok = []
        for key,text in opts.items():
            f = re.search(r"flight ([WXY])\.",text)[1]
            v = dict(choices(base,"1WXY"))[f]
            wins = []
            for menu in menus:
                # Perfect information permits a different second and third flight per leaf.
                for third,z1,z2 in menu:
                    for last_req in (z1,z2):
                        states = {v}
                        for req in ("2XZ",third,last_req):
                            states = {new for old in states for _,new in choices(old,req)}
                        assert states
                # With the actual revelation order, one second flight per schedule
                # and one third flight per visible request must cover both final leaves.
                def third_ok(u,t,x,y):
                    return any(all(list(choices(w,final)) for final in (x,y))
                               for _,w in choices(u,t))
                wins.append({g for g,u in choices(v,"2XZ")
                             if all(third_ok(u,*path) for path in menu)})
            assert any(wins) and not set.intersection(*wins)
            if all(wins):
                ok.append(key)
        return unique(ok)


    DISPATCH = dict(foldedspectrum=recover, arrowbalance=arrows,
                    dirichletnoise=noise, throughbookings=bookings)
    return check(spec)


def r54_hled(spec):
    """Offline mathematical recomputation for the four paired adaptations."""
    from fractions import Fraction as Q
    from functools import lru_cache
    from itertools import combinations, permutations, product
    from math import gcd
    import re


    def unique(keys):
        key, = keys
        return key


    def check(a):
        solver = DISPATCH[a["name"]]
        hist = "\n".join(a["history"])
        assert len(a["options"]) == 3 and len(set(a["options"].values())) == 3
        return "".join(solver(x, hist, a["options"]) for x in a["opening"])


    def cycles(p):
        assert sorted(p) == list(range(len(p)))
        seen,answer = set(),[]
        for i in range(len(p)):
            if i not in seen:
                k = 0
                while i not in seen:
                    seen.add(i)
                    i = p[i]
                    k += 1
                answer.append(k)
        return tuple(answer)


    @lru_cache(None)
    def array(stride):
        # Directly implement ticks on row-column sites before comparing any counts.
        col = []
        for m in (1,)+(3,)*5+(5,)*3+(15,):
            col.append(list(range(m)))
        p = []
        for w in (8,24,40):
            for z in col:
                base = len(p)
                for j in range(w):
                    for k in z:
                        p.append(base+((j+1)%w)*len(z)+(k+(stride if j%2 else 1))%len(z))
        return cycles(p)+(1,1,1)


    def model(text):
        swaps = re.findall(r"\b([a-o])([a-o])\b",text)
        assert len(swaps) == 7 and len(set(sum(swaps,()))) == 14
        k = list(range(15))
        for u,v in swaps:
            a,b = ord(u)-97,ord(v)-97
            k[a],k[b] = b,a
        cols = (1,)*8 + cycles(k[::-1])
        return tuple(l*m//gcd(l,m) for l in (8,24,40)*2 for m in cols for _ in range(gcd(l,m)))+(1,2)


    @lru_cache(None)
    def profile(p):
        # A fixed triple is a union of cycles of a power. Extract the cubic
        # coefficient independently of the closed formula in the proof.
        assert all(120%d == 0 for d in p)
        vals = []
        for t in range(1,121):
            poly = [1,0,0,0]
            for d in p:
                q = gcd(d,t)
                h = d//q
                if h <= 3:
                    for _ in range(q):
                        for j in range(3,h-1,-1):
                            poly[j] += poly[j-h]
            vals.append(poly[3])
        return tuple(vals)


    def triples(opening,hist,opts):
        assert "8,24,40" in hist
        stride = int(re.search(r"odd rows is (\d+)",opening)[1])
        extra = (8,) if "one further disjoint cycle" in hist else ()
        target = profile(array(stride)+extra)
        ok = []
        for key,text in opts.items():
            result = profile(model(text)+extra)
            assert target[:7] == result[:7] and target[-1] == result[-1]
            if result == target:
                ok.append(key)
            else:
                assert any(result[k-1] != target[k-1] for k in (12,20))
        return unique(ok)


    @lru_cache(None)
    def completions():
        # Exhaust all five-edge subsets, independently of the recursive triangulation proof.
        diags = [str(i)+str(j) for i,j in combinations(range(8),2) if 1 < j-i < 7]
        def cross(e,f):
            a,b = e
            c,d = f
            return a<c<b<d or c<a<d<b
        sides = [frozenset(T) for T in combinations(diags,5)
                 if not any(cross(e,f) for e,f in combinations(T,2))]
        assert len(sides) == 132
        all_sets = {U|V for U,V in combinations(sides,2) if not U&V}
        def degree_ok(U):
            D = [2+sum(str(j) in edge for edge in U) for j in range(8)]
            return min(D) >= 4 and max(D) <= 6 and D[2] == D[5] == 4
        good = [S for S in all_sets if degree_ok(S)]
        assert len(all_sets) == 2436 and len(good) == 47
        return all_sets,good


    def chords(opening,hist,opts):
        e = re.search(r"edge is (\d\d)",opening)[1]
        all_sets,good = completions()
        assert "four" in hist and "six" in hist
        if "Forbid the diagonal 25" in hist:
            good = [g for g in good if "25" not in g]
            all_sets = [g for g in all_sets if "25" not in g]
        ok = []
        for key,text in opts.items():
            D = set(re.findall(r"\d\d",text))
            assert len(D) == 3 and e not in D
            assert any(D|{e} <= S for S in all_sets)
            assert all(any((D-{j})|{e} <= S for S in good) for j in D)
            if any(D|{e} <= S for S in good):
                ok.append(key)
        return unique(ok)


    def dot(a,b):
        return sum(u*v for u,v in zip(a,b))


    def tangent(opening,hist,opts):
        c = int(re.search(r"c=(-?\d+)",opening)[1])
        assert c*c == 4*9 and "2cUV" in hist and "t^6" in hist
        # Inverse columns for the given change of coordinates.
        rows = [(1,2,-2),(2,-1,1),(-1,1,1)]
        e = [(Q(1,5),Q(3,10),Q(-1,10)),(Q(2,5),Q(1,10),Q(3,10)),(0,Q(1,2),Q(1,2))]
        assert all(dot(a,z) == (i == j) for i,a in enumerate(rows) for j,z in enumerate(e))
        # Schur complement 9+t^2-c^2/4=t^2. Thus 4u+cv=o(t^4), v=o(t^2).
        ok = []
        for key,text in opts.items():
            direction = tuple(map(int,re.search(r"\(\(([-+0-9,]+)\)\)",text)[1].split(",")))
            x,y,w0 = [dot(direction,a) for a in e]
            assert w0 == 0
            leak = y-Q(c,4)*x
            if leak == 0:
                # The remaining t^3 w=o(t^4) forces w=o(t).
                ok.append(key)
            else:
                # g=g0+t^3 g3 with this nonzero constant term realizes the full
                # family of quadratic counterexamples. Verify coefficients exactly.
                g0 = [z*Q(1,10) for z in e[2]]
                v3 = -Q(1,10)/leak
                g3 = [v3*(s-Q(c,4)*r) for r,s in zip(*e[:2])]
                u,v,w = [dot(a,g3) for a in rows]
                assert 0 < dot(g0,g0) < 1 and dot(direction,g0) == 0
                assert 4*u+c*v == c*u+9*v == w == 0
                assert dot(direction,g3)+dot(rows[-1],g0) == 0
                assert dot(rows[0],g0) == dot(rows[1],g0) == 0
                assert v != 0  # remaining tangent errors have orders five and six
        return unique(ok)


    @lru_cache(None)
    def probe(r,restricted,first,points):
        pts = tuple(combinations(range(len(points)),2))
        sensors = tuple(q for q in product(range(1,5),repeat=2) if not (restricted and q == (2,3)))
        def answers(center,r2):
            x,y = center
            flags = [int((u-x)**2+(v-y)**2 <= r2) for u,v in points]
            return tuple(flags[i]+flags[j] for i,j in pts)
        sig = [answers(s,r) for s in sensors]
        def split(pool,z):
            groups = [[],[],[]]
            for i in pool:
                groups[z[i]].append(i)
            return tuple(map(tuple,groups))
        @lru_cache(None)
        def count(pool,steps):
            if len(pool) <= 1:
                return len(sig)
            if len(pool) > 3**steps:
                return 0
            return sum(all(count(S,steps-1) for S in split(pool,q)) for q in sig)
        initial = split(range(len(pts)),answers(first,4))
        assert tuple(map(len,initial)) == (10,10,1)
        assert all(any(max(map(len,split(pool,q))) <= 9 for q in sig) for pool in initial)
        ways = [count(pool,3) for pool in initial]
        assert all(count(pool,4) for pool in initial)
        if all(ways):
            for B in combinations(sig,3):
                assert any(len({tuple(x[i] for x in B) for i in pool}) < len(pool) for pool in initial)
            return True
        assert ways[0] == 0
        return False


    def echo(opening,hist,opts):
        r = int(re.search(r"scans is (\d+)",opening)[1])
        points = tuple((int(i),int(j)) for i,j in re.findall(r"\((\d),(\d)\)",hist)[:7])
        assert len(set(points)) == 7
        restricted = "Remove (2,3)" in hist
        return unique(key for key,text in opts.items()
                      if probe(r,restricted,tuple(map(int,re.findall(r"\d",text))),points))


    DISPATCH = dict(tripleorbits=triples, twosidedchords=chords,
                    scaletangent=tangent, echopairs=echo)
    return check(spec)


def r54_hlee(spec):
    """Offline mathematical recomputation for the four paired adaptations."""
    from fractions import Fraction as Q
    from functools import lru_cache
    from itertools import combinations, permutations, product
    from math import gcd
    import re


    def unique(keys):
        key, = keys
        return key


    def check(a):
        solver = DISPATCH[a["name"]]
        hist = "\n".join(a["history"])
        assert len(a["options"]) in (2,3) and len(set(a["options"].values())) == len(a["options"])
        return "".join(solver(x, hist, a["options"]) for x in a["opening"])


    def yellow(opening,hist,opts):
        # cos(2theta)^2 fixes the unique theta=pi/(4q) in the stated interval.
        q = {"3":3,r"(5+\sqrt5)/2":5}[opening.split("=")[-1].split("\\)")[0]]
        assert "2n" in hist and "30" in hist
        ok = []
        for key,text in opts.items():
            m = int(re.search(r"A_\{(\d+)\}",text)[1])
            gone = [n for n in range(1,31) if (2*n)%m == 0]
            assert min(gone) > 6
            # Canceled iff sin(n*pi/2) or cos(n*pi/(2q)) vanishes.
            bad = [n for n in gone if n%2 and n%(2*q) != q]
            if bad:
                n = bad[0]
                # After rescaling z/4, the witness integral apart from nonzero
                # factors is integral_0^1 x(1-x)^(2n+1) dx.
                assert Q(1,2*n+2)-Q(1,2*n+3) > 0
            else:
                ok.append(key)
        return unique(ok)


    @lru_cache(None)
    def chains():
        # The ratio solving sqrt(2)(q-1)=q+1 is 3+2 sqrt(2).
        z0,z1 = 3,2
        assert (z0+1,z1) == (2*z1,z0-1)
        sites = list(product("ENWS", (-1,0,1,2)))
        def contact(a,b):
            d = abs("ENWS".index(a[0])-"ENWS".index(b[0]))
            return d%2 == 1 and a[1] == b[1] or d == 0 and abs(a[1]-b[1]) == 1
        edges = {a:[b for b in sites if contact(a,b)] for a in sites}
        def paths(seq):
            if len(seq) == 10:
                if seq[0] in edges[seq[-1]] and len({v[0] for v in seq}) == 4:
                    extra = sum(contact(a,b) for a,b in combinations(seq,2))-10
                    yield seq,extra
                return
            for b in edges[seq[-1]]:
                if b not in seq:
                    yield from paths(seq+(b,))
        ans = tuple(paths((("E",0),)))
        assert len(ans) == 396
        return ans


    def rings(opening,hist,opts):
        level = {"2/q":-1,"2q":1}[re.search(r"is \\\(([^\\]+)\\\)",opening)[1]]
        assert "3+2" in hist
        A = [z for z,e in chains() if e >= (2 if "two additional contacts" in hist else 0)]
        B = [z for z in A if z[3][1] == level]
        ok = []
        for k,text in opts.items():
            t = re.search(r"rays ([ENWS,]+)",text)[1].split(",")
            def fit(z,drop=0):
                return all(i == drop or z[i][0] == x for i,x in zip((1,5,7),t))
            assert len(t) == 3 and any(fit(z) for z in A)
            assert all(any(fit(z,i) for z in B) for i in (1,5,7))
            if any(fit(z) for z in B):
                ok.append(k)
        return unique(ok)


    def endpoint(opening,hist,opts):
        c = int(re.search(r"c=(\d+)",opening)[1])
        assert r"\cos(2s)+2\cos(3s)" in hist and r"6\cos^2(4s)" in hist
        # Laurent coefficients of cos(ks) and i*sin(ks), all rational.
        def co(k):
            return {-k:Q(1,2),k:Q(1,2)}
        def si(k):
            return {-k:Q(-1,2),k:Q(1,2)}
        def total(*terms):
            return {n:sum(f.get(n,0) for f in terms) for n in set().union(*terms)}
        def scale(f,c):
            return {k:c*z for k,z in f.items()}
        def mul(*terms):
            A = {0:Q(1)}
            for B in terms:
                C = {}
                for j,u in A.items():
                    for k,v in B.items():
                        C[j+k] = C.get(j+k,0)+u*v
                A = C
            return A
        a = total(co(2),scale(co(3),2))
        b = total(si(1),si(3))
        assert mul(a,si(1)).get(0,0) == 0
        q = total(scale(mul(co(4),co(4)),6),scale(mul(b,si(1)),c),
                  scale(mul(a,a,co(1)),Q(-1,2)))
        # Constant mode of L V cancels only with -2*mu*log s.
        log_coeff = -2*q.get(0,0)
        assert -2*log_coeff == 4*q.get(0,0)
        return unique(k for k,text in opts.items() if ("attained" in text) == (log_coeff == 0))


    def phased(opening,hist,opts):
        p = "XYZ".index(re.search(r"phase is ([XYZ])",opening)[1])
        F = [int(x) for x in re.findall(r"F\([XYZ]\)=(\d)",hist)]
        assert len(F) == 3
        T = [{int(y) for y in re.findall(r"\d",s)} for s in re.findall(r"\{([0-6],[0-6],[0-6],[0-6])\}",hist)]
        pos,neg = T
        if "remove position 3" in hist:
            pos.remove(3)
        def step(z,k,b):
            x,d,i = z
            return (x+d*k+F[i]*b)%7, d*(-1)**b, (i+1)%3
        def goal(z):
            return z[0] in (pos if z[1] == 1 else neg)
        @lru_cache(None)
        def actions(z,t):
            if not t:
                return (None,) if goal(z) else ()
            return tuple(k for k in (1,2,3) if all(actions(step(z,k,b),t-1) for b in (0,1)))
        z0 = (0,1,p)
        ok = []
        for key,text in opts.items():
            k = int(re.search(r"stride (\d)",text)[1])
            for row in product((0,1), repeat=4):
                reach = {step(z0,k,row[0])}
                for b in row[1:]:
                    reach = {step(z,j,b) for z in reach for j in (1,2,3)}
                assert any(goal(z) for z in reach)
            first,second = [actions(step(z0,k,b),3) for b in (0,1)]
            if first and second:
                assert not set(first)&set(second)
                ok.append(key)
        return unique(ok)


    DISPATCH = dict(lateralstream=yellow,bisectorchain=rings,conormalphase=endpoint,phasepolicy=phased)
    return check(spec)


def r54_hlef(spec):
    """Offline mathematical recomputation for the four paired adaptations."""
    from fractions import Fraction as Q
    from functools import lru_cache
    from itertools import combinations, permutations, product
    from math import gcd
    import re


    def unique(keys):
        key, = keys
        return key


    def check(a):
        solver = DISPATCH[a["name"]]
        hist = "\n".join(a["history"])
        assert len(a["options"]) in (2,3) and len(set(a["options"].values())) == len(a["options"])
        return "".join(solver(x, hist, a["options"]) for x in a["opening"])


    def resonance(opening,hist,opts):
        s = {r"3\pi/2":-1,r"\pi/2":1}[opening.split("=")[-1].split("\\)")[0]]
        assert "10" in hist and "22" in hist and "20" in hist and "14t" in hist
        v = {6:(5,0),10:(11,0),14:(0,10*s)}
        v.update({-j:(x,-y) for j,(x,y) in list(v.items())})
        def mul(z,w):
            a,b = z
            c,d = w
            return a*c-b*d,a*d+b*c
        def entry(j,k,t):
            x = y = Q(0)
            for seq in product(v, repeat=t):
                a = j
                z = (1,0)
                d = 1
                for index,h in enumerate(seq):
                    if index:
                        d *= 1-a*a
                    a += h
                    z = mul(z,v[h])
                if a == k and d:
                    x += Q(z[0],d)
                    y += Q(z[1],d)
            return x,y
        assert all(entry(-1,1,t) == (0,0) for t in (1,2))
        assert all(entry(-1,-1,t) == entry(1,1,t) for t in (1,2,3))
        z = entry(-1,1,3)
        assert z != (0,0)
        # Positive scale factors in exp(-ij*pi/4) have no effect on vanishing.
        phase = [(1,0),(1,-1),(0,-1),(-1,-1)]
        return unique(k for k,text in opts.items()
                      if mul(z,phase[int(re.search(r"j=(\d)",text)[1])])[1] == 0)


    @lru_cache(None)
    def unfilled():
        moves = [(i,b) for b in (0,1) for i in range(13)]
        # Work directly with the twenty-six permutations and their compositions.
        order = [tuple((i+(-1)**b*x)%13 for x in range(13)) for i,b in moves]
        mul = [[order.index(tuple(f[g[x]] for x in range(13))) for g in order] for f in order]
        G = set(range(26))
        def cover(S):
            return {mul[i][j] for i in S for j in S}
        def legal(S):
            return not S&cover(S)
        out = []
        for A in combinations(range(1,13),3):
            if not legal(set(A)):
                continue
            for B in combinations(range(13,26),3):
                S = set(A+B)
                if not legal(S) or any(legal(S|{x}) for x in G-S):
                    continue
                out.append((S,(sum(B)-39)%3,G-{0}-S-cover(S)))
        assert len(out) == 416 and sum(bool(gap) for _,_,gap in out) == 156
        return tuple(out)


    def dihedral(opening,hist,opts):
        h = int(re.search(r"h=(\d+)",opening)[1])
        F = [(S,gap) for S,u,gap in unfilled() if u == h and
             ("Additionally forbid" not in hist or 10 not in S)]
        ok = []
        for k,text in opts.items():
            x,y,z = map(int,re.findall(r"\d+",text))
            W = {x,y+13,z+13}
            assert any(W <= S for S,gap in F)
            assert all(any(gap and W-{v} <= S for S,gap in F) for v in W)
            if any(gap and W <= S for S,gap in F):
                ok.append(k)
        return unique(ok)


    def collider(opening,hist,opts):
        k = int(re.search(r"k=(\d+)",opening)[1])
        rows = [tuple(map(int,v)) for v in re.findall(r"\((\d),(\d),(\d)\)",hist.replace("3,k,9-k",f"3,{k},{9-k}"))]
        assert len(rows) == 11 and all(sum(v) == 12 for v in rows[:10])
        B,C,W = rows[:4],rows[4:10],rows[-1]
        def retain(e,a,d):
            return sum(Q(B[2*e+a][b]*C[2*b+d][j]*W[j],12*12*6) for b,j in product(range(3),repeat=2))
        odds_change = [[retain(e,a,1)/retain(e,a,0) for a in (0,1)] for e in (0,1)]
        valid = all(left == right for left,right in odds_change)
        assert odds_change[0][0] == odds_change[0][1]
        if not valid:
            # Select pre-sampling odds to mask the difference exactly.
            odds = [[Q(1,2)]*2,[Q(1),odds_change[1][0]/odds_change[1][1]]]
            assert all(odds[e][0]*u == odds[e][1]*v for e,(u,v) in enumerate(odds_change))
            prob = lambda o:o/(1+o)
            pop = [sum(prob(odds[e][a])*Q(2-e,3) for e in (0,1)) for a in (0,1)]
            assert pop[1] != pop[0]
        return unique(label for label,text in opts.items() if text.startswith("Accept") == valid)


    def stream(opening,hist,opts):
        h = Q(re.search(r"h=([\d/]+)",opening)[1])
        assert "1/6,2/3,5,2" in hist and "9/10" in hist
        fixed = (Q(1,6),Q(2,3),Q(5),Q(2))
        cases = {Q(3,10):[Q(9,8),Q(5,3)], Q(9,10):[Q(4,5),h]}
        if "8/3" in hist:
            cases[Q(3,10)].append(Q(8,3))
        fits = lambda x:max(x.numerator,x.denominator) <= 10
        def updates(a,b,x):
            return {k:(u,v) for k,(u,v) in enumerate(((a*x,b),(a,b*x))) if fits(u) and fits(v)}
        answers = []
        for k,text in opts.items():
            j = int(re.search(r"with factor (\d)",text)[1])-1
            a,b = [z for i,z in enumerate(fixed) if i not in (0,j)]
            L,R = fixed[0]*fixed[j],a*b
            assert fits(L) and fits(R)
            online = []
            for x,Y in cases.items():
                groups = []
                for y in Y:
                    safe = {i for i,(u,v) in updates(L,R,x).items()
                            if any(fits(s*t) for s,t in updates(u,v,y).values())}
                    assert safe
                    groups.append(safe)
                online.append(set.intersection(*groups))
            if all(online):
                assert not set.intersection(*online)
                answers.append(k)
        return unique(answers)


    DISPATCH = dict(resonantframe=resonance,unfilledset=dihedral,collideraudit=collider,factorstream=stream)
    return check(spec)


def r54_hleg(spec):
    """Offline mathematical recomputation for the four paired adaptations."""
    from fractions import Fraction as Q
    from functools import lru_cache
    from itertools import combinations, permutations, product
    from math import gcd
    import re


    def unique(keys):
        key, = keys
        return key


    def check(a):
        solver = DISPATCH[a["name"]]
        hist = "\n".join(a["history"])
        assert len(a["options"]) in (2,3) and len(set(a["options"].values())) == len(a["options"])
        return "".join(solver(x, hist, a["options"]) for x in a["opening"])


    def blocks(opening,hist,opts):
        n = 30-int(re.search(r"is (\d+)",opening)[1])
        assert "30" in hist or "E^2=E" in hist
        assert "N^6" in hist and "N^7" in hist
        # Enumerate dimensions of all successive images via the conjugate partition.
        # q_i is number of active chains with length at least i.
        cols = [(4,4)+u for u in product(range(1,5),repeat=5)
                if sum(u)+8 == n and tuple(sorted(u,reverse=True)) == u]
        assert len(cols) >= 5
        ok = []
        for key,text in opts.items():
            W = tuple(map(int,re.findall(r"\d+",text)))
            assert len(W) == 6 and sum(W) == 26 and max(W) == 6 and min(W) == 2
            scores = {}
            for q in cols:
                x = sum(q[j]*sum(w>j for w in W) for j in range(7))
                scores.setdefault(x,[]).append(q)
            if len(scores) == len(cols):
                ok.append(key)
            else:
                collision, = [z for z in scores.values() if len(z)>1]
                a,b = collision
                assert a != b and a[:2] == b[:2]
        return unique(ok)


    @lru_cache(None)
    def billet(points):
        from itertools import combinations
        def clear(i,j,X):
            a,b = points[i]
            c,d = points[j]
            x,y,z = abs(a-c),abs(b-d),abs(4*X[i]-4*X[j])
            if j < 5:
                return x*x+y*y+z*z >= 36
            if i >= 5:
                return max(x,y,z) >= 4
            return sum(max(0,w-2)**2 for w in (x,y,z)) >= 9
        assert all(3 <= v <= 17 for p in points for v in p)
        out = []
        for L in combinations(range(9),3):
            for M in combinations(sorted(set(range(9))-set(L)),3):
                if sum(i<5 for i in M) != 2:
                    continue
                X = tuple(0 if i in L else 1 if i in M else 2 for i in range(9))
                if all(clear(i,j,X) for i,j in combinations(range(9),2)):
                    out.append("".join("LMU"[i] for i in X))
        assert len(out) == 28
        return out


    def levels(opening,hist,opts):
        h = re.search(r"level ([LMU])",opening)[1]
        points = tuple((int(x),int(y)) for x,y in re.findall(r"\((\d+),(\d+)\)",hist))
        assert len(points) == 9
        S = [v for v in billet(points) if "Forbid level L" not in hist or v[2] != "L"]
        T = [v for v in S if v[5] == h]
        ok = []
        for key,text in opts.items():
            u = re.search(r"levels ([LMU,]+)",text)[1].split(",")
            fits = lambda v,skip=None:all(i == skip or v[i] == x for i,x in zip((0,1,8),u))
            assert any(fits(v) for v in S)
            assert all(any(v[i] == x for v in T) for i,x in zip((0,1,8),u))
            assert sum(any(fits(v,i) for v in T) for i in (0,1,8)) >= 2
            if any(fits(v) for v in T):
                ok.append(key)
        return unique(ok)


    def rare(opening,hist,opts):
        # Compare powers (r,s) representing n^r (log n)^s. The order is lexicographic.
        a = int(re.search(r"n\^\{-(\d+)\}", opening)[1])
        assert "n^{16}" in hist and "n^{-10}" in hist and "n^{-6}" in hist
        target = (Q(a-16,2),0)
        # Uniform KL upper bounds in the written proof. The square root
        # divergence bound follows from bounded p/q when q>=p/2 and an
        # extra log n when q<p/2.
        limits = {1:(a-10,1),2:(-6,0),3:(-6,-1)}
        assumptions = {1:(-10,0),2:(-6,-1),3:(-6,0)}
        # Independently test both endpoint laws. Conditional on a rare draw,
        # columns give squared probability, squared root, logit and KL sizes.
        at_zero = [(0,0),(0,0),(0,1),(0,0)]
        at_cap = [(-2*a,0),(-a,0),(0,1),(-a,1)]
        def fails(j):
            for row in (at_zero,at_cap):
                # Choose mass with expected excess exactly at the target rate.
                power = tuple(x-y for x,y in zip(target,row[-1]))
                expense = tuple(x+y for x,y in zip(power,row[j-1]))
                if power < (0,0) and expense <= assumptions[j]:
                    return True
            return False
        ok = []
        for key,text in opts.items():
            j = int(re.search(r"D_(\d)",text)[1])
            assert (limits[j] < target) != fails(j)
            if limits[j] < target:
                ok.append(key)
        return unique(ok)


    @lru_cache(None)
    def walks(red_first,budget):
        edges = [(u,v) for u,v in combinations(range(1,10),2)
                 if v-u == 3 or v-u == 1 and (u-1)//3 == (v-1)//3]
        links = {u:[(a+b-u,10*a+b) for a,b in edges if u in (a,b)] for u in range(1,10)}
        base = {25,56,45,69}
        early,late = ((58,36),(78,12))[::1 if red_first else -1]
        @lru_cache(None)
        def done(x,S,t):
            if not S and x == 5:
                return True
            if not t or len(S)>t:
                return False
            return any(done(y,S-{e},t-1) for y,e in links[x])
        assert not done(5,frozenset(base|{58,78}),9)
        def second(x,used,r):
            return {(y,z) for y,f in links[x] for z,g in links[y]
                    if all(done(z,frozenset(base|{r,l})-used-{f,g},budget-4) for l in late)}
        ok = []
        for first,e in links[5]:
            assert all(done(first,frozenset(base|{u,v})-{e},budget-1) for u,v in product(early,late))
            for x,f in links[first]:
                left,right = (second(x,{e,f},u) for u in early)
                if left and right:
                    assert not left&right
                    ok.append(first)
        return set(ok)


    def restore(opening,hist,opts):
        assert all(str(k) in hist for k in (25,56,45,69,58,36,78,12))
        win = walks("red report" in opening,10+("extra unit move" in hist))
        return unique(key for key,text in opts.items() if int(re.search(r"to (\d)",text)[1]) in win)


    DISPATCH = dict(activeblocks=blocks,billetlevels=levels,rareeventloss=rare,repairreports=restore)
    return check(spec)


def r54_hleh(spec):
    """Offline mathematical recomputation for the four paired adaptations."""
    from fractions import Fraction as Q
    from functools import lru_cache
    from itertools import combinations, permutations, product
    from math import gcd
    import re


    def unique(keys):
        key, = keys
        return key


    def check(a):
        solver = DISPATCH[a["name"]]
        hist = "\n".join(a["history"])
        assert len(a["options"]) in (2,3) and len(set(a["options"].values())) == len(a["options"])
        return "".join(solver(x, hist, a["options"]) for x in a["opening"])


    def palettes(opening,hist,opts):
        order = [int(x) for x in re.findall(r"\d+",opening)] + list(range(5,14))
        assert sorted(order) == list(range(1,14))
        if "Interchange labels 11 and 12" in hist:
            order[10],order[11] = order[11],order[10]
        letters = re.search(r"([a-e]+(?:, [a-e]+){11}) and the empty set",hist)[1].split(", ")
        S = dict(enumerate(map(frozenset,letters+[""]),1))
        base = re.search(r"([1-9][a-e](?:,[1-9][a-e]){4})",hist)[1].split(",")
        # Enumerate every attainable support row by row. Choices on distinct
        # rows are independent because the edge alphabets already imply properness.
        support = {}
        for n,i in enumerate(order):
            words = {frozenset()}
            for j in order[n+1:]:
                diff = S[i]-S[j]
                assert diff
                words = {u|{x} for u in words for x in diff}
            assert S[i] in words
            support[i] = words
        ok = []
        for key,text in opts.items():
            tests = base+re.findall(r"\b[1-9][a-e]\b",text)
            assert len(set(tests)) == len(tests) == 7
            required = {i:set() for i in order}
            for t in tests:
                required[int(t[0])].add(t[1])
            keep = {i:{u for u in support[i] if required[i]<=u} for i in order}
            assert all(S[i] in keep[i] for i in order)
            bad = [(i,u) for i in order for u in keep[i] if u<S[i]]
            if not bad:
                ok.append(key)
            else:
                assert any(len(S[i]-u)==1 for i,u in bad)
        return unique(ok)


    @lru_cache(None)
    def grid_completions(O):
        from collections import defaultdict
        counts = defaultdict(int)
        solutions = defaultdict(list)
        for X in permutations(range(1,8)):
            if any(a==b for a,b in zip(X,O)):
                continue
            # Starting at a circle, go horizontally first, then vertically.
            seen = set()
            j = 0
            while j not in seen:
                seen.add(j)
                j = X.index(O[j])
            if len(seen)!=7:
                continue
            rows = []
            for a,r in enumerate(O):
                b = X.index(r)
                direction = 1 if a<b else -1
                crossings = [k for k in range(a+direction,b,direction) if (X[k]-r)*(O[k]-r)<0]
                rows.append((a,b,crossings))
            if sum(len(z) for a,b,z in rows) != 4:
                continue
            pair = X[1],X[3]
            counts[pair] += 1
            for c,d,e,f,g in product(range(3),repeat=5):
                u = (0,c,d,e,1,f,g)
                for a,b,ks in rows:
                    x = u[a]
                    for k in ks:
                        x = (2*u[k]-x)%3
                    if x!=u[b]:
                        break
                else:
                    solutions[pair].append((X,u))
        return counts,solutions


    def grid(opening,hist,opts):
        pin = int(re.search(r"is ([012])",opening)[1])
        O = tuple(map(int,re.search(r"\b([1-7](?:,[1-7]){6})\b",hist)[1].split(",")))
        assert r"u_1=0" in hist and r"u_5=1" in hist and "four crossings" in hist
        counts,solutions = grid_completions(O)
        ok = []
        loose = set()
        for key,text in opts.items():
            pair = tuple(map(int,re.findall(r"\d+",text)))
            assert counts[pair]>=3 and len(solutions[pair])==2
            before = [(X,u) for X,u in solutions[pair] if "u_6=2" not in hist or u[5]==2]
            values = {u[2] for X,u in before}
            assert len(values)==1 and not values.intersection(loose)
            loose.update(values)
            if pin in values:
                ok.append(key)
        assert loose == {0,1,2}
        return unique(ok)


    @lru_cache(None)
    def fixed_words(h,sign):
        # Enumerate fixed words using cycles of the actual coordinate map.
        from collections import Counter
        caps = (2,3)*6
        seen = set()
        tab = Counter({(0,0):1})
        for i in range(12):
            if i in seen:
                continue
            j = (h-i)%12 if sign==1 else (h-i+6)%12
            assert caps[i]==caps[j]
            seen.update((i,j))
            new = Counter()
            for x in range(-caps[i],caps[i]+1):
                if i==j and sign*x!=x:
                    continue
                row = (x,) if i==j else (x,sign*x)
                w,b = sum(map(abs,row)),sum(row)
                for (a,c),mult in tab.items():
                    new[a+w,c+b] += mult
            tab = new
        return tuple(tab[d,0] for d in range(31))


    @lru_cache(None)
    def expansion(j,b,t):
        # Expand the proposed two formal expressions independently of h.
        def multiply(factors):
            data = {(0,0):1}
            for cap,r,s in factors:
                nxt = {}
                for (d,q),z in data.items():
                    for a in range(-cap,cap+1):
                        idx = d+r*abs(a),q+s*a
                        nxt[idx] = nxt.get(idx,0)+z
                data = nxt
            return [data.get((i,0),0) for i in range(31)]
        A = multiply([(j,1,1)]*2+[(2,2,2)]*b+[(3,2,2)]*(5-b))
        B = multiply([(2,2,0)]*t+[(3,2,0)]*(5-t))
        return tuple(x+y for x,y in zip(A,B))


    def signed(opening,hist,opts):
        h = int(re.search(r"h=(\d+)",opening)[1])
        assert h%2 == 0 and "i+6" in hist and "h-i" in hist and "5-b" in hist
        limit = 16 if "degree sixteen" in hist else 30
        actual = tuple(a+b for a,b in zip(fixed_words(h,1),fixed_words(h,-1)))
        ok = []
        profiles = []
        for key,text in opts.items():
            j,b,t = map(int,re.search(r"A_\{(\d)(\d)\}\+B_(\d)",text).groups())
            val = expansion(j,b,t)
            assert actual[:6]==val[:6]
            profiles.append(val)
            if actual[:limit+1]==val[:limit+1]:
                ok.append(key)
            else:
                assert any(actual[i]!=val[i] for i in (6,12))
        assert len({x[:12] for x in profiles})==2 and len({x[:13] for x in profiles})==3
        return unique(ok)


    @lru_cache(None)
    def timecost(n,s):
        return 2*s*s+10*s if n==s else 2*timecost(n//2,s)+20*n+30


    def cutoff(opening,hist,opts):
        k = int(re.search(r"k=(\d+)",opening)[1])
        assert "2s^2+10s" in hist and "20n+30" in hist and "ws/4" in hist
        assert "17" in hist and all(x in hist for x in ("(4,2)","(k,4-k)","(2,4)","(2,5)","(4,3)"))
        slack = int(re.search(r"1560",hist)[0])+(8 if "allowance by 8" in hist else 0)
        cuts = {key:2**int(re.search(r"2\^(\d)",text)[1]) for key,text in opts.items()}
        assert set(cuts.values())=={4,8,16}
        other = tuple(cuts.values())
        def can_run(jobs,seq,budget):
            cost = sum(timecost(32*m,s)-timecost(32*m,16) for (m,w),s in zip(jobs,seq))
            err4 = sum(w*s for (m,w),s in zip(jobs,seq))
            return cost<=budget and err4<=4*17
        def branches(first,budget):
            out = []
            for job,next_jobs in [((4,2),((2,4),(4,3))),((k,4-k),((2,5),(4,3)))]:
                feasible = []
                for last in next_jobs:
                    jobs = [(1,1),job,last]
                    seconds = {s for s in other if any(can_run(jobs,(first,s,t),budget) for t in other)}
                    assert seconds # all starts pass the clairvoyant-path test
                    feasible.append(seconds)
                out.append(set.intersection(*feasible))
            return out
        ok = []
        for key,first in cuts.items():
            plan = branches(first,slack)
            assert plan==branches(first,1560)==branches(first,1568)
            if all(plan):
                assert not set.intersection(*plan)
                ok.append(key)
            else:
                assert sum(bool(s) for s in plan)==1
        # Another four time units beyond the neutral change remove uniqueness at k=2.
        if k==2:
            assert sum(all(branches(f,1572)) for f in other)==2
        return unique(ok)


    DISPATCH = dict(palettewitness=palettes,gridtransport=grid,
                    signedfactororbits=signed,cutoffbudget=cutoff)
    return check(spec)


def r54_hlei(spec):
    """Offline mathematical recomputation for the four paired adaptations."""
    from fractions import Fraction as Q
    from functools import lru_cache
    from itertools import combinations, permutations, product
    from math import gcd
    import re


    def unique(keys):
        key, = keys
        return key


    def check(a):
        solver = DISPATCH[a["name"]]
        hist = "\n".join(a["history"])
        assert len(a["options"]) in (2,3) and len(set(a["options"].values())) == len(a["options"])
        return "".join(solver(x, hist, a["options"]) for x in a["opening"])


    @lru_cache(None)
    def cubic_packet(cayley):
        """Check the log through order 3 by multiplication of noncommuting words."""
        def multiply(*factors):
            p = {"":Q(1)}
            for t in factors:
                q = {}
                for u,a in p.items():
                    for v,b in t.items():
                        if len(u+v)<=3:
                            q[u+v] = q.get(u+v,0)+a*b
                p = {k:v for k,v in q.items() if v}
            return p
        def pulse(X,s):
            return {"":Q(1),X:Q(s),X*2:Q(1,2),X*3:Q(s,4 if cayley else 6)}
        def inner(y,z):
            return multiply(pulse(y,1),pulse(z,1),pulse(y,-1),pulse(z,-1))
        def packet(y,z):
            w = multiply(pulse("X",1),inner(y,z),pulse("X",-1),inner(z,y))
            assert w.pop("")==1 and all(len(t)==3 for t in w)
            # log(1+w)=w because w squared is beyond the retained degree.
            return w
        left,right = packet("Y","Z"),packet("Z","Y")
        assert left=={"XYZ":1,"XZY":-1,"YZX":-1,"ZYX":1}
        assert right=={w:-x for w,x in left.items()}
        return True


    @lru_cache(None)
    def axis_images(triples):
        from collections import Counter
        # Each sign reversal toggles all packets using that axis. Enumerating sign
        # choices handles necessity and sufficiency without guessing any invariant.
        images = {0:""}
        for x in "ABCDEFGHIJK":
            mask = sum(1<<i for i,t in enumerate(triples) if x in t)
            images.update({a^mask:u+x for a,u in images.items()})
        assert len(images)==2048
        # Verify independently the minimal failing subcollection size.
        counts = Counter()
        dep = []
        parity = {0:0}
        for t in triples:
            m = sum(1<<(ord(x)-65) for x in t)
            base = len(parity)
            parity.update({a+base:b^m for a,b in parity.items()})
        for subset,mask in parity.items():
            if not mask:
                counts[bin(subset).count("1")] += 1
                dep.append(subset)
        assert counts=={0:1,8:7}
        checks=[sum(1<<(i-1) for i in t) for t in (
            (2,3,4,5,8,9,11,12),(2,3,6,7,9,10,11,13),(1,3,4,5,6,7,9,14))]
        assert all(mask in dep for mask in checks)
        return images,checks


    def axes(opening,hist,opts):
        assert cubic_packet("1-X/2" in hist)
        triples=tuple(re.findall(r"\b[A-K]{3}\b",hist))
        assert len(triples)==14 and len({frozenset(t) for t in triples})==14
        ref=re.search(r"orientation ([pq])",opening)[1]+re.search(r"\b[pq]{13}\b",hist)[0]
        images,checks=axis_images(triples)
        good=[]; distances=set(); match_two=0
        for key,text in opts.items():
            w=re.search(r"\b[pq]{14}\b",text)[0]
            assert w.count("p")==7 and sum(a!=b for a,b in zip(w,w[1:]))==3
            diff=sum(1<<i for i,(a,b) in enumerate(zip(w,ref)) if a!=b)
            distances.add(bin(diff).count("1"))
            bits=[bin(diff&c).count("1")%2 for c in checks]
            assert bits[0]==0 and ((diff in images)==(not any(bits)))
            match_two+=not any(bits[:2])
            if diff in images:
                good.append(key)
                assert len(images[diff])==7
        assert len(distances)==1 and match_two==2
        return unique(good)


    @lru_cache(None)
    def survey(board,missing,triple,extra):
        from collections import Counter
        # Add cells in descending depth. The component is maintained by union-find,
        # separately from the breadth-first construction in the written proof.
        result=Counter()
        for other in permutations(sorted(set(missing)-set(triple))):
            if extra and other[0]>=other[3]:
                continue
            fills=dict(zip("ABCDEFGHI",triple+other))
            x=[int(z) if z.isdigit() else fills[z] for z in board]
            assert sorted(x)==list(range(1,50)) and x[-1]==43
            indices={d:i for i,d in enumerate(x)}
            par={}; volume={}; size={}
            def find(j):
                while j!=par[j]:
                    par[j]=par[par[j]]
                    j=par[j]
                return j
            obs=[]
            for d in range(49,19,-1):
                i=indices[d]
                par[i]=i;volume[i]=d;size[i]=1
                for t in (i-1,i+1,i-7,i+7):
                    if t not in par or abs(t//7-i//7)+abs(t%7-i%7)!=1:
                        continue
                    q=find(t)
                    if i!=q:
                        par[q]=i
                        volume[i]+=volume[q]
                        size[i]+=size[q]
                if d in (26,24,20):
                    j=find(48)
                    obs.append(size[j] if d!=24 else volume[j]-23*size[j])
            result[tuple(obs)]+=1
        assert sum(result.values())==(360 if extra else 720)
        return result


    def watershed(opening,hist,opts):
        V=int(re.search(r"required (\d+) units",opening)[1])
        lines=[s for s in hist.splitlines() if re.fullmatch(r"[0-9A-I ]+",s) and len(s.split())==7]
        board=tuple(" ".join(lines).split())
        assert len(board)==49 and set(board)>set("ABCDEFGHI")
        missing=tuple(map(int,re.search(r"\b\d+(?:,\d+){8}\b",hist)[0].split(",")))
        extra="D is shallower than G" in hist
        H,L=map(int,re.findall(r"footprint was (\d+)",hist))
        assert (H,L)==(11,19)
        keep={mask:[] for mask in range(1,8)}
        for key,text in opts.items():
            triple=tuple(map(int,re.findall(r"\d+",text)))
            assert len(set(triple))==len(triple)==3 and sum(triple)==69
            d=survey(board,missing,triple,extra)
            for mask in keep:
                if any(all(not(mask>>j&1) or x==v for j,(x,v) in enumerate(zip(t,(H,V,L)))) for t in d):
                    keep[mask].append(key)
        assert all(len(keep[m])==3 for m in (1,2,4,5))
        assert all(len(keep[m])>=2 for m in (3,6))
        return unique(keep[7])


    def trace(opening,hist,opts):
        # Write l=2^-n n^-d, a=n^w. The kernel of backward evolution is bounded
        # by one. Holder gives the n exponent below. For necessity take compactly
        # supported v proportional to sqrt(l)/(sqrt(n)*a) in the rescaled variable.
        odd=int(re.search(r"d_n=(\d+)",opening)[1])
        even=int(re.search(r"d_n=(\d+)",hist)[1])
        assert "2^{-n}n^{-d_n}" in hist and "n^{1/4}" in hist
        assert "p=4/j" in hist and "n^{-b/4}" in hist and "1/2-1/p" in hist
        passing=[set(),set()]
        for key,text in opts.items():
            j,b=map(int,re.search(r"D\((\d),(\d)\)",text).groups())
            p=Q(4,j)
            assert p>1
            for i,(d,w) in enumerate(((even,Q(1,4)),(odd,0))):
                assert d>=0
                # Normalized upper estimate as a power of n.
                upper=w-d*(Q(1,2)-1/p)-Q(b,4)
                assert upper<0 # every option controls a single coordinate
                # Check the same two thresholds from the normalized bump.
                v=-Q(1,2)-d*Q(1,2)-w
                assert 2*(v+w+d*Q(1,2))==-1 # divergence at the common center
                dv=v+d-d/p
                lam_v=v-d/p
                # In powers of 2^n both derivative and reaction terms have exponent
                # -1/2+1-1/p, exactly the common proposed scale.
                assert -Q(1,2)+1-1/p==Q(1,2)-1/p
                is_counterexample=max(dv,lam_v)<=-Q(b,4)
                assert is_counterexample==(upper==-Q(1,2))
                if 2*upper<-1:
                    passing[i].add(key)
                else:
                    assert is_counterexample
        assert all(len(x)==2 for x in passing)
        return unique(passing[0]&passing[1])


    def hull_area(points):
        def cross(a,b,c):
            return (b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])
        def half(seq):
            stack=[]
            for p in seq:
                while len(stack)>1 and cross(stack[-2],stack[-1],p)<=0:
                    stack.pop()
                stack.append(p)
            return stack[:-1]
        z=sorted(points)
        v=half(z)+half(z[::-1])
        return sum(cross((0,0),x,y) for x,y in zip(v,v[1:]+v[:1]))


    def spokes(opening,hist,opts):
        reserve=re.search(r"is ([D-H]{2})",opening)[1]
        pts={x:(int(a),int(b)) for x,a,b in re.findall(r"([A-Z])=\((-?\d+),(-?\d+)\)",hist)}
        assert len(set(pts.values()))==len(pts)==11
        assert all(x*x+y*y==625 for x,y in pts.values())
        assert "DE or FG" in hist and "HF or the reserve pair" in hist
        initial=[(0,0),(25,0)]
        X={key:re.search(r"endpoint ([UVW])",text)[1] for key,text in opts.items()}
        assert len({hull_area(initial+[pts[x]]) for x in X.values()})==1
        threshold=1860 if "Raise the required area" in hist else 1850
        def eligible(x,pair):
            allowed=set()
            for y in "JKL":
                score=max(hull_area(initial+[pts[x],pts[y],pts[z]]) for z in pair)
                assert not 1850<=score<1860
                if score>=threshold:
                    allowed.add(y)
            assert allowed # all first cuts work on every path in hindsight
            return allowed
        rows=[set(),set()]
        assert not set("DE")&set("FG")
        for key,x in X.items():
            left=eligible(x,"DE") & eligible(x,"FG")
            right=eligible(x,"HF") & eligible(x,reserve)
            if left:
                rows[0].add(key)
            if right:
                rows[1].add(key)
            assert not (left & right) # second action must respond to row
        assert all(len(s)==2 for s in rows)
        return unique(rows[0]&rows[1])


    DISPATCH=dict(pulseaxes=axes,watershedsurvey=watershed,windowedtrace=trace,spokepolicy=spokes)


    if __name__=="__main__":
        from pathlib import Path
        import json
        source=Path(__file__).with_name("r54_hlei.json")
        for a in json.loads(source.read_bytes()):
            opts=a["options"]
            tests=0
            histories=[a["history"],[a["recap"]],a["history"]+[a["neutral"]],a["history"][:]]
            j,s=a["trim"]
            histories[-1][j-1]=histories[-1][j-1].replace(s,"",1).strip()
            for hist in histories:
                for direction in (1,-1):
                    for order in permutations(opts):
                        q=dict(name=a["name"],opening=a["opening"][::direction],history=hist,
                               options=dict(zip("ABC",(opts[k] for k in order))))
                        result=check(q)
                        assert "".join(order["ABC".index(k)] for k in result)==a["gold"][::direction]
                        tests+=1
            print(a["name"],a["intent"],a["split"],tests,"passed")
    return check(spec)


def r54_lean(spec):
    def check(a):
        """Rebuild the current polynomials after every reduction. Use no marked answers."""
        import re
        from math import comb

        assert a['name']=='rolleladder'
        text='\n'.join(a.get('history',[])) or a.get('recap','')
        if text:
            assert 'L=(2+x+x³)², M=(4+4x+3x³)², N=(1+2x+3x³)², S=(1+x)² and T=(h+3x)²' in text
            assert all(s in text for s in ('x>0','[p,q]=p q′−p′ q','(5−3h)−36x−x²A(x)','(3h−5)(1+4x)−x²B(x)'))
        starts={letter:re.fullmatch(r'Prove the reduction lemma with divisor ([LMN])\.',s).group(1)
                for letter,s in a['options'].items()}
        assert set(starts.values())==set('LMN') and len(starts)==3

        def mul(p,q):
            r=[0]*(len(p)+len(q)-1)
            for i,u in enumerate(p):
                for j,v in enumerate(q):r[i+j]+=u*v
            return r

        def divide(p,q):
            # Exact polynomial division, used only to verify the two supplied simplifications.
            p=p[:]
            r=[0]*(len(p)-len(q)+1)
            for i in reversed(range(len(r))):
                assert p[i+len(q)-1]%q[-1]==0
                r[i]=p[i+len(q)-1]//q[-1]
                for j,v in enumerate(q):p[i+j]-=v*r[i]
            assert not any(p)
            return r

        def bracket(p,q):
            out=[0]*(len(p)+len(q)-2)
            for i,u in enumerate(p):
                for j,v in enumerate(q):
                    if i!=j:out[i+j-1]+=(j-i)*u*v
            while out and not out[-1]:out.pop()
            return out

        def clear(p):
            # Disprove by opposite signs, or prove by direct coefficient signs on (0,infinity)
            # or on the two halves via x=1+t and x=1/(1+t). No numerical root sampling.
            assert p
            b=next(u for u in p if u)
            if b*p[-1]<0 or b*sum(p)<=0:return False
            if all(b*v>=0 for v in p):return True
            for q in (p,p[::-1]):
                for j in range(len(q)):
                    assert b*sum(comb(i,j)*v for i,v in enumerate(q) if i>=j)>=0
            return True

        def solve(line):
            h=int(re.search(r'h=([12])\.',line).group(1))
            roots=dict(L=[2,1,0,1],M=[4,4,0,3],N=[1,2,0,3],S=[1,1],T=[h,3])
            initial={k:mul(f,f) for k,f in roots.items()}
            complete=[]
            without_fourth=[]
            reached=set()
            def walk(state,used,divisors):
                for label,p in state.items():
                    path=used+label
                    n=len(path)
                    idx=''.join(sorted(path))
                    reached.add(idx)
                    ok=clear(p)
                    if idx in ('NST','MNST'):
                        f=divisors[0]
                        base=f if n==3 else mul(mul(f,f),divisors[1])
                        coeff=divide(p,base)
                        c=(5-3*h if n==3 else 3*h-5)
                        assert coeff[0] and coeff[0]%c==0
                        scale=coeff[0]//c
                        assert coeff[1]==(-36 if n==3 else 4*c)*scale
                        assert len(coeff)>2 and all(v*scale<0 for v in coeff[2:])
                    elif n==3:
                        assert ok==(idx in ('LMN','LMS','LST','MST'))
                    elif n==4:
                        if idx in ('LMNS','LMNT'):
                            assert next(u for u in p if u)*sum(p)<0
                        if idx=='LMST':assert next(u for u in p if u)*p[-1]<0
                        assert ok==(idx=='LNST')
                    if n==5:
                        assert ok
                        without_fourth.append(path)
                        if clear(divisors[-1]):complete.append(path)
                        continue
                    if ok or n==4:
                        walk({k:bracket(p,q)for k,q in state.items()if k!=label},path,divisors+[p])
            walk(initial,'',[])
            assert len(reached)==30 and 'LMT' not in reached
            assert all(any(z[0]==k for z in without_fourth)for k in starts.values())
            wins=[label for label,k in starts.items() if any(z[0]==k for z in complete)]
            assert len(wins)==1
            return wins[0]
        return ''.join(solve(line)for line in a['opening'])
    return check(spec)


def r54_leanc(spec):
    def check(a):
        """Enumerate the actual coefficients acting on the ideal, without a marked key."""
        from itertools import product
        import re
        assert a['name']=='orbitlifts'
        text='\n'.join(a.get('history',[])) or a.get('recap','')
        if text:
            assert all(t in text for t in ('𝔽₁₁[t]/(t⁴)','P(P(u))=u','P(u)≡−u modulo t²','unordered','xy'))
            rows=re.findall(r'^([1-4]) +\{(\d+),(\d+)\} +([hr]|\d+)$',text,re.M)
            assert len(rows)==4
        else:
            rows=[('1','2','5','h'),('2','1','7','7'),('3','7','10','3'),('4','3','9','r')]
        data=[(int(x),int(y),int(Y),s)for x,y,Y,s in rows]
        assert {x for x,y,Y,s in data}==set(range(1,5))
        opts={i:int(re.fullmatch(r'Restore the last sum as (\d+)\.',s).group(1))for i,s in a['options'].items()}
        mod=11
        F=range(mod)
        # On u=tx+t²y+t³z a polynomial reduces to the seven displayed coefficients.
        def step(u,co):
            x,y,z=u
            b,c,d,e,f,g,k=co
            return (-x%mod,(b-y+d*x+e*x*x)%mod,(c-z+d*y+f*x+2*e*x*y+g*x*x+k*x**3)%mod)
        def twice(u,co):
            return step(step(u,co),co)
        # The middle coordinate of P² differs from y by -2dx regardless of b,e.
        assert [d for d in F if twice((1,0,0),(0,0,d,0,0,0,0))[1]==0]==[0]
        # All row sums in the middle coordinate are fixed. With d=0 they fix b,e.
        slopes=[(b,e) for b,e in product(F,repeat=2)if all((b+e*x*x-y-Y)%mod==0 for x,y,Y,s in data)]
        assert len(slopes)==1
        b,e=slopes[0]
        # c+g x² cancels on composition since x changes sign. Two test points suffice
        # for necessity here. Verify the surviving choice over the entire ideal below.
        lifts=[(f,k)for f,k in product(F,repeat=2)
               if all(twice((x,0,0),(b,0,0,e,f,0,k))==(x,0,0)for x in (1,2))]
        assert len(lifts)==1
        f,k=lifts[0]
        assert all(twice(u,(b,0,0,e,f,0,k))==u for u in product(F,repeat=3))
        # For any fixed orientation z+Z is independent of z, so start with z=0.
        possible={}
        for c,g in product(F,repeat=2):
            co=b,c,0,e,f,g,k
            reports=[]
            for x,y,Y,s in data:
                marks=set()
                for j,l in ((y,Y),(Y,y)):
                    q=step((x,j,0),co)
                    assert q[:2]==(mod-x,l) and step(q,co)==(x,j,0)
                    marks.add(q[-1])
                assert len(marks)==2
                reports.append(marks)
            possible[c,g]=reports
        def solve(line):
            h=int(re.fullmatch(r'The recorded sum in row one is h=(\d+)\.',line).group(1))
            feasible=[]
            for i,r in opts.items():
                sums=[int({'h':h,'r':r}.get(s,s))for x,y,Y,s in data]
                failures={cg:{j for j,(v,L)in enumerate(zip(sums,row))if v not in L}for cg,row in possible.items()}
                # Each of the four three-row restrictions has its own polynomial witness.
                assert all(any(fail<={j} for fail in failures.values())for j in range(4))
                full=[cg for cg,fail in failures.items()if not fail]
                if full:
                    assert len(full)==1
                    feasible.append(i)
            assert len(feasible)==1
            return feasible[0]
        return ''.join(solve(line)for line in a['opening'])
    return check(spec)


def r54_leand(spec):
    def check(a):
        import re
        from itertools import product, combinations, permutations
        from fractions import Fraction as F
        history='\n'.join(a.get('history',[])) or a.get('recap','')
        choices=a['options']

        if a['name']=='turntransport':
            def pairs(s):
                links=[tuple(map(int,g))for g in re.findall(r'(\d\d)-(\d\d)',s)]
                d={x:y for i,j in links for x,y in ((i,j),(j,i))}
                assert len(links)==12 and set(d)==set(range(24))
                return [d[j]for j in range(24)]
            t=pairs(history or '00-04 01-18 02-16 03-09 05-20 06-13 07-11 08-10 12-19 14-15 17-22 21-23')
            def turn(h):return [i//3*3+(i+h)%3 for i in range(24)]
            def cycle(x):
                pool=set(range(24));out=[]
                while pool:
                    v=min(pool);n=0
                    while v in pool:pool.remove(v);v=x[v];n+=1
                    out.append(n)
                return sorted(out)
            def local(s,t):
                w=[s[t[i]]for i in range(24)]
                assert cycle(w)==[1,2,6,15] and cycle([w[s.index(t[i])]for i in range(24)])==[2,2,10,10]
                fixed=[i for i in range(24)if s[i]==t[i]]
                assert len(fixed)==1
                root=fixed[0];seen=[root]
                for q in seen:
                    for v in (s[q],t[q]):
                        if v not in seen:seen.append(v)
                assert len(seen)==24
                return root
            def equivalent(s,u):
                r=turn(1)
                x,y=local(s,t),local(r,u)
                todo=[x];labels={x:y}
                for v in todo:
                    for old,new in ((s,r),(t,u)):
                        i,j=old[v],new[labels[v]]
                        if i not in labels:labels[i]=j;todo.append(i)
                        if labels[i]!=j:return False
                return len(set(labels.values()))==24
            def solve(line):
                s=turn(1 if 'h=+1.'in line else -1)
                assert 'h=+1.'in line or 'h=−1.'in line
                matches=[]
                for i,val in choices.items():
                    u=pairs(val)
                    if equivalent(s,u):matches.append(i)
                    elif not equivalent([s.index(x) for x in range(24)],u):
                        # Reversing only the second block of the source gives an
                        # isomorphism once independent block reversals are allowed.
                        z=turn(1)
                        z[3:6]=turn(-1)[3:6]
                        assert equivalent(z,u)
                assert len(matches)==1
                return matches[0]

        elif a['name']=='wrapwindows':
            if history:
                assert all(s in history for s in ('17n','D(x−r)<1','D(y−h)<1','D(z)<1','D(x+2y+3z)<1','D(−x+3y+2z)<1'))
            v=((1,-1),(2,3),(3,2),(-1,0),(0,-1))
            def det(a,b):return a[0]*b[1]-a[1]*b[0]
            def center(x):return (x+8)%17-8
            def possible(h,r):
                t=(center(r+2*h),center(-r+3*h))
                # Each coordinate has only one possible representative. Omitting
                # a bound makes its error free, leaving a single projection.
                for col in v:
                    assert abs(center(det(col,t)))<sum(abs(det(col,w))for w in v)
                assert max(map(abs,t))<7
                # For an interior target, the plane slice of the closed cube has
                # vertices with three saturated coordinates. Their mean is interior
                # precisely if every coordinate can avoid both respective endpoints.
                vertices=[]
                for i,j in combinations(range(5),2):
                    rest=[k for k in range(5)if k not in (i,j)]
                    for values in product((-1,1),repeat=3):
                        y=dict(zip(rest,values))
                        w=tuple(-t[k]-sum(y[l]*v[l][k]for l in rest)for k in range(2))
                        y[i]=F(det(w,v[j]),det(v[i],v[j]))
                        y[j]=F(det(v[i],w),det(v[i],v[j]))
                        if max(map(abs,y.values()))<=1:vertices.append(y)
                return bool(vertices) and all(abs(sum(y[k]for y in vertices))<len(vertices)for k in range(5))
            def solve(line):
                h=int(re.search(r'h=(\d+)',line).group(1))
                win=[k for k,s in choices.items()if possible(h,int(re.search(r'r=(\d+)',s).group(1)))]
                assert len(win)==1
                return win[0]

        elif a['name']=='movingproducts':
            if history:
                assert all(z in history for z in ('t(1+at)/(1+bt)','(X−rY)(Y−sX)','Q(m(2h,3),m(3h,5))','X²+Y²=O(t⁻³)'))
            def order(u,v):
                # Denominators have constant term 1, so compare exact numerator orders.
                a,b=u;c,d=v
                return 2 if a+d!=b+c else 3 if a*d!=b*c else 99
            def m(p,t):return t*(1+p[0]*t)/(1+p[1]*t)
            def solve(line):
                h=int(re.search(r'h=(\d+)',line).group(1))
                target=[(2*h,3),(3*h,5)]
                wins=[];coverage=[]
                for i,s in choices.items():
                    nums=list(map(int,re.findall(r'\d+',s)))
                    assert len(nums)==8
                    slopes=[tuple(nums[k:k+2])for k in range(0,8,2)]
                    ok=[]
                    for j in (0,1):
                        first,second=slopes[j],slopes[j+2]
                        width=order(first,second)
                        assert width<=3
                        safe=order(first,target[j])>=width
                        ok.append(safe)
                        if not safe:
                            vals=[]
                            for t in (F(1,100),F(1,1000),F(1,10000)):
                                r=m(first,t);w=1/(2*abs(r-m(second,t)))
                                q=lambda u,v:abs((r-m(u,t))*(1-r*m(v,t)))*w
                                assert all(q(slopes[k+j],slopes[k+1-j])<=1 for k in (0,2))
                                vals.append(q(target[j],target[1-j]))
                            assert vals[2]>5*vals[1]>25*vals[0]
                    coverage.append(ok)
                    if all(ok):wins.append(i)
                assert len(wins)==1 and all(sum(b)==2 for b in zip(*coverage))
                return wins[0]

        elif a['name']=='fifthrootgap':
            if history:
                assert all(z in history for z in ('y a^h−ω','Q(0,Z)=3/8','1−G(a/y)','G(T)=(1+T+T²+T³+T⁴)/5'))
            def times(p,q):
                return [sum(p[i]*q[j]for i in range(len(p))for j in range(len(q))if i+j==k)
                        for k in range(len(p)+len(q)-1)]
            p=[0,1,0,0,1];q=[F(3,8),0,0,F(3,2),0,0,1]
            gap=[i-j for i,j in zip(times(times(p,p),p),times(q,q))]
            assert gap==[-F(9,64),0,0,-F(1,8)]+[0]*9
            # The radical count excludes every possible gcd degree under a small gap.
            for c in range(4):
                for d in range(c+1):assert 12-d+1>3+6+c-d
            def solve(line):
                h=int(re.search(r'h=(\d+)',line).group(1));wins=[]
                for key,s in choices.items():
                    y=int(re.search(r'ω\^(\d+)',s).group(1))
                    direct=0;blocked=0;derivative=set()
                    for x in range(5):
                        # Compute G in the basis 1,w,w²,w³ with w⁴=−1−w−w²−w³.
                        counts=[sum((j*(x-y))%5==k for j in range(5))for k in range(5)]
                        co=[F(n-counts[4],5)for n in counts[:4]]
                        assert co[1:]==[0,0,0]
                        b=1-co[0]
                        if 1-b*b:
                            assert 3*4>2*5 and b==0
                            direct+=1
                        elif (y+x*h)%5!=1:
                            derivative.add((y+x*h)%5)
                        else:
                            assert p[1]==q[6]==1 and q[0]==F(3,8)
                            blocked+=1
                    assert direct==1 and len(derivative)+blocked==4 and len(derivative)>=3
                    if not blocked:wins.append(key)
                assert len(wins)==1
                return wins[0]

        else:
            raise KeyError(a['name'])
        return ''.join(solve(line)for line in a['opening'])
    return check(spec)


def r54_leane(spec):
    def check(a):
        from itertools import product,permutations,combinations
        from fractions import Fraction as F
        import re
        history='\n'.join(a.get('history',[])) or a.get('recap','')
        choices=a['options']

        if a['name']=='conjugaterepair':
            if history:
                assert all(k in history for k in ('order 8','u(u−1)+v(v−1)+k²','mod 4','b_h≠b₃','any word'))
            # Rotation vectors reduce modulo 4 because conjugation doubles them.
            triples=[(u,v,k)for u,v,k in product(range(4),repeat=3)if (u*(u-1)+v*(v-1)+k*k)%4==0]
            def solve(line):
                h=int(re.search(r'h=([12])',line).group(1))-1
                wins=[]
                for key,s in choices.items():
                    i,j=[int(z,2)for z in re.findall(r'[01]{3}',s)]
                    Z={format(n,'03b')for n in [0,i,j,i^j]}
                    assert len(Z)==4
                    kernel={tuple(int(k)*4 for k in z)for z in Z}
                    cases=[[],[]]
                    for r in triples:
                        d=tuple(2*x%8 for x in r)
                        defect=tuple(2*x%8 for x in d)
                        if d in kernel or defect not in kernel:continue
                        # xgx=g^{-1}, so the displacement of any word ranges over these multiples.
                        legal=set()
                        for m in range(4):
                            t=tuple(m*x%8 for x in d)
                            if all(x in (0,4)for x in t)and t[h]!=t[2]:legal.add(m)
                        cases[any(defect)].append(legal)
                    assert all(cases)and any(map(bool,cases[0]))
                    if all(cases[0])and all(cases[1]):
                        assert not set.intersection(*cases[0],*cases[1])
                        wins.append(key)
                assert len(wins)==1
                return wins[0]

        elif a['name']=='rationalstride':
            if history:
                assert all(s in history for s in ('K(u)=(1+u)/(1−u)','g(t+h)','simple roots','g(t)→0'))
            def solve(line):
                h=int(re.search(r'h=([23])',line).group(1))
                wins=[]
                for key,s in choices.items():
                    data=[int(x)for x in re.findall(r'\d+',s)]
                    assert len(data)==len(set(data))==12
                    A,B=data[:6],data[6:]
                    for j in (1,2):assert sum(x**j for x in A)==sum(x**j for x in B)
                    for j in (2,3):assert sorted(x%j for x in A)==sorted(x%j for x in B)
                    # Reconstruct backward from the absence of factors past the last index.
                    m={}
                    for j in range(max(data),-1,-1):
                        m[j-h]=m.get(j,0)-(j in A)+(j in B)
                    assert all(i>0 or not z for i,z in m.items())
                    assert sum(m.values())==0 and sum(map(abs,m.values()))==10
                    for j in range(1,max(data)+h+1):
                        assert m.get(j,0)-m.get(j-h,0)==(j in A)-(j in B)
                    if max(map(abs,m.values()))==1:wins.append(key)
                assert len(wins)==1
                return wins[0]

        elif a['name']=='cutdefect':
            if history:
                assert all(s in history for s in ('N^(h/20) H(N)','N^(−h/20) R(N)','d(n)=max(b(n)−n,0)','O(N^(1/2))'))
            def solve(line):
                h=F(int(re.search(r'h=(\d+)',line).group(1)),20)
                passes=[]
                for key,s in choices.items():
                    p,u,v=map(int,re.findall(r'\d+',s));A=F(u,v)
                    assert p>=1 and 1<A<p+1
                    # Two extremizing families. Check their costs and the inequalities
                    # from summing crossings over all cuts or counting on just one cut.
                    a=(A-1)/p;b=A/(p+1)
                    assert 1+a*p==b*(p+1)==A
                    assert 0<a<=F(1,2) and 0<b<=F(2,3)
                    for scale in (2,3):
                        n1=scale**a.denominator
                        shift=scale**a.numerator
                        assert (n1*shift**p)**v==n1**u and shift<n1
                        n2=scale**b.denominator
                        width=scale**b.numerator
                        assert (width**(p+1))**v==n2**u and width<n2
                    if a+h<=F(1,2) and b-h<=F(1,2):passes.append(key)
                assert len(passes)==1
                return passes[0]

        elif a['name']=='chorddeficits':
            if history:
                assert all(s in history for s in ('0,0,30,90,180','−60','150','(h,r,18−r,13−h)','q(x)=f(x)+x²'))
            values=[0,0,30,90,180]
            slopes=[F(y-x)for x,y in zip(values,values[1:])]
            def feasible(ds):
                # Reverse envelope: given a right supporting slope, the largest
                # admissible left slope is forced by twice the area of the tent.
                u=F(150)
                for s,d in reversed(list(zip(slopes,ds))):
                    b=u-s
                    if b<=d:return False
                    l=s-d*b/(b-d)
                    a=s-l
                    # Exact integral at the intersection of the supporting lines.
                    x=b/(a+b)
                    assert a*x*x+b*(1-x)**2==d and l<=s<=u
                    u=l
                return u>=-60
            def solve(line):
                h=int(re.search(r'h=(\d+)',line).group(1))
                good=[]
                for key,s in choices.items():
                    r=int(re.search(r'r=(\d+)',s).group(1))
                    ds=[h,r,18-r,13-h]
                    assert min(ds)>0 and sum(ds)==31
                    assert all(feasible(ds[:j]+[0]+ds[j+1:])for j in range(4))
                    if feasible(ds):good.append(key)
                assert len(good)==1
                return good[0]

        else:
            raise KeyError(a['name'])
        return ''.join(solve(line)for line in a['opening'])
    return check(spec)


def r54_leanf(spec):
    def check(a):
        import re
        from itertools import product,permutations,combinations
        from fractions import Fraction as F
        history='\n'.join(a.get('history',[])) or a.get('recap','')
        choices=a['options']

        if a['name']=='quotientrepair':
            if history:assert all(s in history for s in ('e_h+z e_(23−h)','(1+t²)(at+bt²)','1,e_8,e_9,e_11,e_12','t¹⁴'))
            def det(rows):
                if len(rows)==1:return rows[0][0]
                return sum((-1)**i*x*det([q[:i]+q[i+1:] for q in rows[1:]])for i,x in enumerate(rows[0])if x)
            def evaluate(h,z,r,a0,b0):
                if h==0:
                    basis=[{j:1}for j in (8,9,11,12)]
                    co=lambda v:(v[10],v[13])
                else:
                    basis=[{j:1}for j in (8,9,10)]+[{h:1,23-h:z}]
                    co=lambda v:(v[23-h]-z*v[h],v[13])
                def apply(p,v):
                    w=[0]*14
                    for i,x in p.items():
                        for j,y in v.items():
                            if i+j<14:w[i+j]+=x*y
                    return co(w)
                p={1:a0,2:b0,3:a0,4:b0}
                rows=[apply({r:1},v)+apply(p,v)for v in basis]
                return det(rows)
            def solve(line):
                h=int(re.search(r'h=(\d+)',line).group(1));good=[]
                for key,s in choices.items():
                    r=int(re.search(r't\^(\d+)',s).group(1))
                    # Homogeneous quadratic in the second multiplier. These three
                    # probes decide identical vanishing at each fixed obstruction.
                    def possible(H,z):
                        return any(evaluate(H,z,r,b,c)for b,c in [(1,0),(0,1),(1,1)])
                    assert possible(0,0) or possible(h,0)
                    if not (possible(0,0)and possible(h,0)):continue
                    # Each matrix entry has degree at most three in z after these
                    # choices. Thirteen exact evaluations prove a constant determinant.
                    vals={evaluate(h,z,r,0 if h==11 else z+1,1)for z in range(13)}
                    assert len(vals)==1 and 0 not in vals
                    for x in range(5):
                        assert evaluate(h,x,r,1,x)==0 if h==11 else evaluate(h,x,r,x,1)==0
                    good.append(key)
                assert len(good)==1
                return good[0]

        elif a['name']=='kernelorders':
            env=history or '(1,11,4) (10,3,3) (7,4,2) (7,2,4) (11,9,4) (8,9,4)'
            def parse(s):
                rows=[tuple(map(int,m))for m in re.findall(r'\((\d+),(\d+),(\d+)\)',s)]
                return [r for r in rows if r!=(1,0,0)]
            if history:assert all(s in history for s in ('C₁₂×C₁₂×C₆','{h,12}','{4,12}','{3,12}','{2,12}'))
            given=parse(env)
            assert len(given)==6
            def solve(line):
                h=int(re.search(r'h=(\d+)',line).group(1))
                target=[[h,12],[4,12],[3,12],[2,12]]
                wins=[]
                for key,s in choices.items():
                    pairs=given+parse(s)
                    assert len(pairs)==8
                    passed=set()
                    for u,v in product(range(12),range(0,12,2)):
                        orders=[next(j for j in range(1,13)if j*(a+b*u+c*v)%12==0)for a,b,c in pairs]
                        fail=tuple(i for i in range(4)if sorted(orders[2*i:2*i+2])!=target[i])
                        passed.add(fail)
                    if ()in passed:wins.append(key)
                    else:assert all((i,)in passed for i in range(4))
                assert len(wins)==1
                return wins[0]

        elif a['name']=='doubleclock':
            if history:assert all(s in history for s in ('T(n)=n(n+h)/2','n=8q+r','P(n)=n+16D_r(q)','q(q+a)(q+b)(q+c)'))
            def solve(line):
                h=int(re.search(r'h=(\d+)',line).group(1));wins=[]
                for key,s in choices.items():
                    rows=[tuple(map(int,row))for row in re.findall(r'\((-?\d+),(-?\d+),(-?\d+)\)',s.replace('−','-'))]
                    assert len(rows)==8
                    def P(n):
                        q,r=divmod(n,8)
                        b,c,d=rows[r]
                        return n+16*(-1)**r*q*(q+b)*(q+c)*(q+d)
                    # Five values decide an integer identity of degree at most four.
                    valid=all(P(n)+P(-n-h)==-h for n in range(40))
                    for k in (1,2,3,4,9):
                        N=2**k
                        T=lambda n:n*(n+h)//2%N
                        assert len({P(j)%(2*N) for j in range(2*N)})==2*N
                        pairs={(T(i),T(P(i)))for i in range(2*N)}
                        if k<5:assert all(i==j for i,j in pairs)
                        else:assert (len(pairs)==N)==valid
                    if valid:wins.append(key)
                assert len(wins)==1
                return wins[0]

        elif a['name']=='neighborcaps':
            if history:assert all(s in history for s in ('S₁≤h','S₃≤46−h','S₂≤p, S₄≤q, S₅≤r','170000'))
            def invert(w):
                root=F(w[0]-w[1]+w[2]-w[3]+w[4],2)
                v=[root]
                for x in w[:-1]:v.append(x-v[-1])
                assert v[-1]+v[0]==w[-1]
                return v
            def solve(line):
                h=int(re.search(r'h=(\d+)',line).group(1))
                wins=[]
                for key,s in choices.items():
                    p,q,r=map(int,re.findall(r'\d+',s))
                    c=[h,p,46-h,q,r]
                    v=invert(c)
                    z=invert([1/x for x in v])
                    w=z[1:]+z[:1]
                    assert min(v)>0 and min(w)>=0
                    assert all(w[i-1]+w[i]==1/v[i]for i in range(5))
                    assert sum(x*y for x,y in zip(w,c))==5
                    total=coarse=1
                    for t,u in zip(v,c):
                        total*=t;coarse*=u
                    assert coarse==188760*32
                    if total<170000:wins.append(key)
                assert len(wins)==1
                return wins[0]
        else:raise KeyError(a['name'])
        return ''.join(solve(line)for line in a['opening'])
    return check(spec)


def r54_leang(spec):
    def check(a):
        from itertools import product,permutations,combinations
        from fractions import Fraction as F
        import re
        history='\n'.join(a.get('history',[])) or a.get('recap','')
        choices=a['options']
        if a['name']=='tracetransfer':
            if history:assert all(x in history for x in ('A²+B²=AB+I','Y=(3S−4I)/2','m₂≤1/2'))
            def solve(line):
                h=F(re.search(r'h=([\d/]+)',line).group(1))
                wins=[]
                for key,s in choices.items():
                    u,op,C=re.search(r'(\d+)m₂([+−])m₃≤([\d/]+)',s).groups()
                    u,C=F(u),F(C);v=1 if op=='+'else -1
                    assert u*h*h+v*h**3<=C
                    # Subtract a nonnegative (1+v t)(t-c)^2 from the hypothesis.
                    c=(h+v*F(1,2))/(1+v*h)
                    L=u-(1-2*v*c)
                    B=C+c*c+(v*c*c-2*c)*h
                    # L*m2 - [C + quadratic's other terms] <=0
                    neg=False
                    for x,y in [(F(-1),F(3,5)),(F(-3,20),F(1)),(F(-1),F(7,10))]:
                        if not x<=h<=y:continue
                        w=(y-h)/(y-x)
                        for t in (x,y):
                            z=(2*t+4)/3
                            assert 3*z>=2 and z<=2 and (3*z-2+2-z)/2==z
                        sq=w*x*x+(1-w)*y*y;cu=w*x**3+(1-w)*y**3
                        if sq>F(1,2)and u*sq+v*cu<=C:neg=True
                    if L>0 and B<=L/2:
                        assert not neg
                        wins.append(key)
                    else:assert neg
                assert len(wins)==1
                return wins[0]

        elif a['name']=='residuerows':
            from math import gcd
            G=[(i,j)for i in (2,3,4)for j in range(1,i+1)if i%j==0]
            def orbit(c):
                D=dict(zip(G,c));out=[]
                for row,x in product((2,3,4),range(12)):
                    z=(row,x); seen={}
                    while z not in seen:
                        seen[z]=len(seen)
                        i,b=z
                        j=gcd(i,b)
                        z=(2+(j-1)%3,(i//j*b+D[i,j])%12)
                    out.append((row,seen[z],len(seen)-seen[z]))
                return sorted(out)
            if history:assert 'c=(10,1,9,11,11,h,9)'in history and '2+((g−1) mod 3)'in history
            def solve(line):
                h=int(re.search(r'h=(\d+)',line)[1])
                c=(10,1,9,11,11,h,9)
                possible=set()
                for u,r,s,t in product((1,5,7,11),range(0,12,2),range(0,12,3),range(0,12,4)):
                    shift={2:r,3:s,4:t}
                    possible.add(tuple((u*x+shift[2+(j-1)%3]-i//j*shift[i])%12 for (i,j),x in zip(G,c)))
                wins=[]
                for key,s in choices.items():
                    d=tuple(map(int,re.findall(r'\d+',s)))
                    assert len(d)==7 and orbit(c)==orbit(d)
                    for i,j in combinations(range(7),2):
                        assert any((p[i],p[j])==(d[i],d[j])for p in possible)
                    a0,a1,_,_,a4,a5,_=d
                    pre=(a0+a4+a5)%3==0 if h%3==0 else (a0+a4+a5)%3!=0
                    pre=pre and (a1-a5-a0+(9+h)*(a0+a4))%4==0
                    assert pre==(d in possible)
                    if d in possible:wins.append(key)
                assert len(wins)==1
                return wins[0]
        elif a['name']=='pairedrows':
            if history:assert all(z in history for z in ['modulo 7','V_0 belongs to class 1','V_2 and V_h belong to class 2'])
            # Enumerate one complete ring. Every extension to both rings restricts to it,
            # and copying its rim labels to the other ring always gives an extension.
            valid=set()
            for rim in product((1,2,3),repeat=7):
                if any(rim[i]==rim[i-1]for i in range(7)):continue
                V=tuple(6-rim[i]-rim[i-1]for i in range(7))
                assert all((rim*2+V).count(j)==7 and V.count(j)%2 for j in (1,2,3))
                valid.add(V)
            def solve(line):
                h=int(re.search(r'h=(\d+)',line)[1]);wins=[]
                for key,s in choices.items():
                    pins={0:1,2:2,h:2}
                    pins.update({int(i):int(j)for i,j in re.findall(r'V_(\d+) in class (\d+)',s)})
                    assert len(pins)==5
                    for omit in pins:
                        assert any(all(v[i]==t for i,t in pins.items()if i!=omit)for v in valid)
                    prescribed=[*pins.values()]
                    assert any(all((prescribed+list(z)).count(j)%2 for j in (1,2,3))for z in product((1,2,3),repeat=2))
                    if any(all(v[i]==t for i,t in pins.items())for v in valid):wins.append(key)
                assert len(wins)==1
                return wins[0]
        elif a['name']=='taildiagonal':
            if history:assert '{0,4,−h}'in history and 't_k=b_k+m(b_k)t_(k+1)'in history
            def solve(line):
                h=int(re.search(r'h=(\d+)',line)[1])
                wins=[]
                for key,s in choices.items():
                    m=tuple(map(int,re.search(r'multipliers (\d+), (\d+), (\d+) for',s).groups()))
                    rules=list(zip((0,4,-h),m))
                    assert min(m)>1
                    R=max(abs(b)//(u-1)for b,u in rules)
                    # Strict decrease outside and integrality of the next tail give this invariant interval.
                    assert all(abs(b)<(R+1)*(u-1)for b,u in rules)
                    E={x:{(x-b)//u for b,u in rules if (x-b)%u==0 and (x or b)}for x in range(-R,R+1)}
                    assert all(v in E and v!=x and x not in E[v]for x in E for v in E[x])
                    assert any(len(v)>1 for v in E.values())
                    live=set(E)
                    while live:
                        reduced={x for x in live if E[x]&live}
                        if reduced==live:break
                        live=reduced
                    if not live:wins.append(key)
                    else:
                        # Nontrivial cycles cannot be made solely of zero digits.
                        assert any(x in E[z]for x in live for y in E[x]for z in E[y])
                assert len(wins)==1
                return wins[0]
        else:raise KeyError(a['name'])
        return ''.join(solve(line)for line in a['opening'])
    return check(spec)


def r54_leanh(spec):
    def check(a):
        from itertools import product,permutations,combinations
        from fractions import Fraction as F
        import re
        history='\n'.join(a.get('history',[])) or a.get('recap','')
        choices=a['options']
        if a['name']=='ratioinduction':
            if history:assert all(q in history for q in ('T=(3,4,6,h)','R(t)=(t+1)/t','D_x(X)=R(y)R(z)R(w)/R(x)'))
            def R(t):return F(t+1,t)
            def solve(line):
                h=int(re.search(r'h=(\d+)',line)[1])
                P=dict(zip('xyzw',map(R,(3,4,6,h))))
                wins=[]
                for key,s in choices.items():
                    i=re.search(r'D_([xyz])',s)[1];assert f'R({i}) downstairs'in s
                    c=P['x']*P['y']*P['z']*P['w']/P[i]**2
                    assert c>1 and (1/(c-1)).denominator!=1
                    # A branch has unboundedly many free solutions precisely when two fixed
                    # numerators attain c and the remaining numerator can cancel the denominator.
                    u=1;pairs=[]
                    while R(u)**2>=c:
                        if R(u)<c:
                            v=1/(c/R(u)-1)
                            if v.denominator==1:
                                assert u<=v
                                pairs.append((u,v.numerator))
                        u+=1
                    if not pairs:wins.append(key)
                    else:
                        for u,v in pairs:
                            assert R(u)*R(v)==c
                            assert all(R(u)*R(v)*R(q)/R(q)==c for q in (1,37))
                assert len(wins)==1
                return wins[0]
        elif a['name']=='reciprocalpath':
            if history:assert 'Q_h(X)=X⁸−14X⁶+57X⁴−hX²+12'in history and '1,√2,√3'in history
            from math import prod
            def solve(line):
                h=int(re.search(r'h=(\d+)',line)[1]);wins=[]
                for key,s in choices.items():
                    q=[dict(U=1,V=2,W=3)[x]for x in re.findall(r'\b[UVW]\b',s)]
                    assert sorted(q)==[1,1,2,2,2,3,3] and max(q)*4<16
                    # Independent matching expansion of the tridiagonal determinant.
                    coef=[(-1)**m*sum(prod(q[i]for i in c)for c in combinations(range(7),m)
                                if all(i+1<j for i,j in zip(c,c[1:])))for m in (1,2,3,4)]
                    assert (coef[0],coef[1],coef[3])==(-14,57,12)
                    if coef[2]==-h:wins.append(key)
                    else:assert coef[3]!=0 and coef[2]+h!=0
                assert len(wins)==1
                return wins[0]
        elif a['name']=='retractcounts':
            from itertools import combinations_with_replacement
            if history:assert 'p^15'in history and 'p^6'in history and 'C_1 × C_1'in history
            def solve(line):
                h=int(re.search(r'h=(\d+)',line)[1])
                L=[z for z in combinations_with_replacement(range(1,7),h)if sum(z)==15]
                wins=[]
                simultaneous=set(L)
                for key,s in choices.items():
                    p,j,k,n=re.search(r'Hom\((p?)G, C_(\d+) × C_(\d+)\)\| ≤ p\^(\d+)',s).groups()
                    j,k,n=map(int,(j,k,n))
                    def cost(z):return sum(min(e-int(bool(p)),i)for e in z for i in (j,k))
                    satisfying=[z for z in L if cost(z)<=n]
                    simultaneous.intersection_update(satisfying)
                    bad=[z for z in L if z.count(1)<2]
                    minimizer=[1]+[2]*(h-1)
                    for i in reversed(range(h)):minimizer[i]+=min(6-minimizer[i],15-sum(minimizer))
                    assert cost(minimizer)==min(map(cost,bad))
                    assert any(cost(z)>n for z in L)
                    if all(z.count(1)>=2 for z in satisfying):wins.append(key)
                    else:assert tuple(minimizer)in satisfying
                assert len(wins)==1 and simultaneous
                return wins[0]
        elif a['name']=='shiftorders':
            from math import gcd
            if history:assert 'multiple 30'in history and 'f(2)<f(23) and f(8)<f(h)'in history
            # Build the functions from independently chosen divisibility classes.
            T=[]
            for i,j,k in product(range(2),range(3),range(5)):
                row=[(2 if u%2==i else 1)*(3 if u%3==j else 1)*(5 if u%5==k else 1)for u in range(30)]
                m=(-row.index(30))%30
                assert all(f==gcd(u+m,30) for u,f in enumerate(row))
                T.append(row)
            assert len(set(map(tuple,T)))==30
            def solve(line):
                h=int(re.search(r'h=(\d+)',line)[1]);wins=[]
                for key,s in choices.items():
                    x,y,z=map(int,re.search(r'f\((\d+)\)<f\((\d+)\)<f\((\d+)\)',s).groups())
                    pairs=[(2,23),(8,h),(x,y),(y,z)]
                    def yes(conditions):return any(all(row[u]<row[v]for u,v in conditions)for row in T)
                    assert all(yes(sub)for sub in combinations(pairs,3))
                    if yes(pairs):wins.append(key)
                assert len(wins)==1
                return wins[0]
        else:raise KeyError(a['name'])
        return ''.join(solve(line)for line in a['opening'])
    return check(spec)


def r54_leani(spec):
    def check(a):
        from itertools import product,permutations,combinations
        from fractions import Fraction as F
        import re
        history='\n'.join(a.get('history',[])) or a.get('recap','')
        choices=a['options']
        if a['name']=='companionremainder':
            if history:assert all(s in history for s in ('B=X(X+1)(X+2)(X+3)','ω+r+r², s+h²','r(s+h s²), s','degree below 4N'))
            # In Z[X]/q one has X²=−X−1. Verify the base for every positive even N via its square.
            def times(p,q):
                a,b=p;c,d=q
                return a*c-b*d,a*d+b*c-b*d
            B=(1,0)
            for i in range(4):B=times(B,(i,1))
            assert tuple(x%4 for x in B)==(3,0)
            A=times(B,B)
            assert (A[0]%4,A[1]%4)==(1,0)
            assert (((-A[0]-1)//2)%2,(-A[1]//2)%2)==(1,0)
            def mul(a,b):
                c,d=times((a%2,a//2),(b%2,b//2))
                return c%2+2*(d%2)
            def solve(line):
                h={'ω':2,'ω²':3}[re.search(r'h=(ω²?)',line)[1]]
                wins=[]
                for key,s in choices.items():
                    ell={'c':lambda v:v%2,'d':lambda v:v//2,'c+d':lambda v:v%2^(v//2)}[s.split()[-1].rstrip('.')]
                    W={(0,0)};depth=0
                    while True:
                        V=set(W)
                        for r,b in W:
                            for t in range(4):
                                if ell(t)==b:
                                    V.add((2^r^mul(r,r),ell(t^mul(h,h))))
                                    V.add((mul(r,t^mul(h,mul(t,t))),ell(t)))
                        if W==V:
                            wins.append(key);break
                        depth+=1
                        if any(v==1 for v,_ in V):
                            assert depth>=2;break
                        W=V
                assert len(wins)==1
                return wins[0]
        elif a['name']=='primeoverlaps':
            if history:assert all(x in history for x in ('D(acf,bcf)=h','D(bce,cdf)=2','D(ade,bcd)=2','F(P(abcdef))=P(abcdef)'))
            V='abcdef'
            counts={}
            def matches(z):
                u,v,t=z
                if z not in counts:
                    counts[z]={s for s in permutations(V)if sum(s[V.index(i)]in v for i in u)==t}
                return counts[z]
            I={s for s in permutations(V)if all(s[V.index(j)]==i for i,j in zip(V,s))}
            assert len(I)==76
            def solve(line):
                h=int(re.search(r'h=(\d+)',line)[1]);wins=[]
                for key,s in choices.items():
                    x,y,t=re.search(r'D\((\w+),(\w+)\)=(\d+)',s).groups()
                    tests=[matches(k)for k in [('acf','bcf',h),('bce','cdf',2),('ade','bcd',2),(x,y,int(t))]]
                    assert set.intersection(*tests)
                    assert all(I.intersection(*z)for z in combinations(tests,3))
                    if I.intersection(*tests):wins.append(key)
                assert len(wins)==1
                return wins[0]
        elif a['name']=='coupledcharts':
            if history:assert 'a=((15)(34), h, (12354))'in history and 'b=((125),(135),(1234))'in history
            def perm(c):
                result=list(range(5))
                for cycle in re.findall(r'\((\d+)\)',c):
                    idx=[int(i)-1 for i in cycle]
                    for i,j in zip(idx,idx[1:]+idx[:1]):result[i]=j
                assert sorted(result)==list(range(5))
                return tuple(result)
            def compose(x,y):return tuple(x[i]for i in y)
            def inverse(x):return tuple(x.index(i)for i in range(5))
            def solve(line):
                h=re.search(r'h=(\(\d+\))',line)[1]
                src=[compose(inverse(perm(b)),perm(a0))for a0,b in zip(['(15)(34)',h,'(12354)'],['(125)','(135)','(1234)'])]
                wins=[]
                for key,s in choices.items():
                    target=[perm(t)for t in s.split(', ')]
                    assert len(target)==3
                    M={tuple(compose(p,u)==compose(v,p)for u,v in zip(src,target))for p in permutations(range(5))}
                    assert all(any(m[i] and m[j] for m in M)for i,j in combinations(range(3),2))
                    if (True,True,True)in M:wins.append(key)
                assert len(wins)==1
                return wins[0]
        elif a['name']=='cubicenvelope':
            if history:assert 'z³+z²+u z+v'in history and 'z³+z²+h u z+w'in history
            # Both polynomial identities in x, beta, gamma have separate degree at most six.
            # Exact interpolation on the seven-point grid proves them identically.
            for x,p,q in product(range(-3,4),repeat=3):
                A=x+p;B=q+x*p;C=x*q
                V=q*q+x*(p-x)*q+x*x*(x*x+x*p+p*p)
                assert B*B*(A*A-B)-A**3*C==(p*p-q)*V
                assert 4*V==(2*q+x*(p-x))**2+3*x*x*(x+p)**2
            def solve(line):
                h=F(re.search(r'h=([\d/]+)',line)[1]);wins=[]
                def f(t):return t*t*(1-t)
                for key,s in choices.items():
                    a0,b0,k=re.search(r'(\d*)v\+(\d*)w≥([\d/]+)',s).groups()
                    a0,b0,k=int(a0 or 1),int(b0 or 1),F(k)
                    assert F(4,27)*(a0+b0)>k
                    D=a0+b0*h*h;E=a0+b0*h**3
                    t=2*D/(3*E);M=a0*f(t)+b0*f(h*t)
                    # M - X²(D-EX) = (X-t)²(EX + D/3).
                    assert 2*t*E-D/3==D and t*E==2*D/3 and D*t*t/3==M
                    if M<=k:wins.append(key)
                    else:
                        v=k*f(t)/M;w=k*f(h*t)/M
                        assert 0<v<f(t) and 0<w<f(h*t) and a0*v+b0*w==k
                assert len(wins)==1
                return wins[0]
        else:raise KeyError(a['name'])
        return ''.join(solve(line)for line in a['opening'])
    return check(spec)


def r54_leanj(spec):
    def check(a):
        from itertools import product,permutations,combinations
        from fractions import Fraction as F
        import re
        history='\n'.join(a.get('history',[])) or a.get('recap','')
        choices=a['options']
        if a['name']=='doublelift':
            if history:assert all(x in history for x in ['U(Y)=Y³−Y','A(Y)=Y²+1','E_+=−Y−3','E_−=−2Y²+2Y−2','C_z=AB−U E_z','B_h=B+hU','T²(z²−1)²','T⁴(U(Y)B_h(Y)−T C_z(Y))² + T⁹'])
            def solve(line):
                h=int(re.search(r'h=(\d+)',line)[1]);winners=[]
                for altered in (False,True):
                    wins=[]
                    for key,s in choices.items():
                        y=int(s.split('=')[-1].rstrip('.').replace('−','-'))
                        d=3*y*y-1;A=y*y+1;B=A+y
                        assert y**3==y and d and A and B
                        # Check the exceptional branches directly through degree 9.
                        # Only W[0:6] and H[0:4] are needed since ord W>=4 and ord H>=2.
                        Y=[F(y)]+[F(0)]*5
                        def mul(v,w):
                            return [sum(v[j]*w[i-j]for j in range(i+1))for i in range(6)]
                        def parts():
                            D=mul(Y,Y)
                            U=[p-t for p,t in zip(mul(D,Y),Y)]
                            P=D[:];P[0]+=1
                            W=[p-t for p,t in zip(U,[0]+P)]
                            return W,U,P
                        for n in range(1,6):
                            Y[n]-=parts()[0][n]/d
                        W,U,P=parts()
                        assert not any(W)
                        # For z²≠1, V=(z²-1)/d is a simple root after division by T².
                        passed=0
                        for sign,E in enumerate((-y-3,-2*y*y+2*y-2)):
                            if altered:E=-3*A-E
                            # W has order >=4. The T² coefficient of H comes from
                            # U=T A+W and U*(B+hU) - T*(A*B-U*E).
                            b2=h*A*A+A*E
                            Eseries=[2*t-2*p if sign else -t-3*int(i==0) for i,(t,p)in enumerate(zip(Y,P))]
                            if altered:Eseries=[-3*p-r for p,r in zip(P,Eseries)]
                            Bseries=[p+t for p,t in zip(P,Y)]
                            C=[x-r for x,r in zip(mul(P,Bseries),mul(U,Eseries))]
                            H=[x-r for x,r in zip(mul(U,[p+h*u for p,u in zip(Bseries,U)]),[0]+C)]
                            assert H[:3]==[0,0,b2]
                            if b2:
                                V=F(b2,d)
                                Y[4]+=V
                                assert parts()[0][4]**2==H[2]**2
                                delta=(2*H[2]*H[3]+1-2*b2*parts()[0][5])/(2*b2*d)
                                Y[5]+=delta
                                assert 2*parts()[0][4]*parts()[0][5]==2*H[2]*H[3]+1
                                Y[4]-=V;Y[5]-=delta
                                assert (d*V)**2==b2**2 and 2*d*d*V
                                passed+=1
                            else:
                                assert not any(H[:3]) and 4+2*3>9 and 9%2
                        assert passed>=1
                        if passed==2:wins.append(key)
                    assert len(wins)==1
                    winners.append(wins[0])
                assert winners[0]!=winners[1]
                return winners[0]
        elif a['name']=='membershipfork':
            from functools import lru_cache
            if history:assert '3, 5 or 9'in history and 'at most 10'in history and 'at most two successive'in history
            profile='(1,1,1,1,2,1,3,3,3,3,3)'
            if history:assert profile in history
            weights=list(map(int,profile[1:-1].split(',')))
            def study(h,row):
                w=dict(enumerate(row,1));V=frozenset(w)-{h}
                def link(i,j):return abs(i-j)in (3,5,9)
                @lru_cache(None)
                def cap(S):
                    if not S:return 0
                    i=min(S);R=S-{i}
                    return min([w[i]+cap(R)]+[max(w[i],w[j])+cap(R-{j})for j in R if link(i,j)])
                def split(S,i):
                    return [(0,S-{i}),(w[i],frozenset(j for j in S-{i}if not link(i,j)))]
                results={}
                for key,s in choices.items():
                    i=int(re.search(r'whether (\d+) belongs',s)[1]);assert i in V
                    sides=[]
                    for c,S in split(V,i):
                        nxt={j for j in S if all(c+b+cap(R)<=10 for b,R in split(S,j))}
                        sides.append((c+cap(S),nxt))
                    results[key]=sides
                wins=[k for k,B in results.items()if all(c<=10 or N for c,N in B)]
                assert len(wins)==1
                return wins[0],results
            def solve(line):
                h=int(re.search(r'h=(\d+)',line)[1])
                k,res=study(h,weights)
                assert all(max(c for c,N in B)==11 and any(c<=10 or N for c,N in B)for B in res.values())
                assert min(c for c,N in res[k])>10 and not set.intersection(*(N for c,N in res[k]))
                other={11:[3,3,3,2,1,3,1,1,1,1,3],7:[1,3,3,3,3,2,3,1,1,1,1]}[h]
                alt,branches=study(h,other)
                assert sorted(other)==sorted(weights) and alt!=k
                assert all(max(c for c,N in B)==11 and any(c<=10 or N for c,N in B)for B in branches.values())
                assert int(re.search(r'whether (\d+) belongs',choices[alt])[1])=={11:1,7:10}[h]
                return k
        elif a['name']=='reflectedsamples':
            if history:assert 'P(X)=X⁶+X³−2X²−X−1'in history and 'W_h(X)=X¹¹+h X⁷'in history and 'D(z_i)L(v)'in history
            P=(-1,-1,-2,1,0,0,1)
            assert [sum(c*x**i for i,c in enumerate(P))for x in [0,1,-1]]==[-1,-2,-2]
            assert [i*c%3 for i,c in enumerate(P)if i]==[2,2,0,0,0,0]
            def solve(line):
                h=int(re.search(r'h=(\d+)',line)[1]);answers=[]
                for H in (h,4-h):
                    R=[0]*12;R[7]=H;R[11]=1
                    for i in range(11,5,-1):
                        v=R[i]
                        for j,c in enumerate(P):R[i-6+j]-=v*c
                    assert R[5]!=0
                    wins=[]
                    for key,s in choices.items():
                        p,q=map(int,re.search(r'=(\d+)X⁴−(\d+)X²−1',s).groups())
                        D=(-1,0,-q,0,p,0)
                        assert all(sum(y*x**j for j,y in enumerate(D))==x*x-1 for x in (0,1,-1))
                        def op(V):return [(-1)**j*x+D[j]*V[5]for j,x in enumerate(V)]
                        for j in range(6):
                            u=[int(z==j)for z in range(6)]
                            assert op(op(u))==u
                            if j<5:assert op(u)==[(-1)**j*x for x in u]
                        if op(R[:6])==[-q for q in R[:6]]:wins.append(key)
                    assert len(wins)==1
                    answers.append(wins[0])
                assert answers[0]!=answers[1]
                return answers[0]
        elif a['name']=='cycleweights':
            if history:assert 'max(a_(i+2),a_(i+4)) ≥ 10'in history and 'c_h=2w_h'in history and 'w_i≥2'in history
            def paths(step):
                # Enumerate actual directed cycles rather than omitted sets.
                def visit(path):
                    for jump in (step,step*2):
                        j=(path[-1]+jump)%9
                        if j==path[0]:yield path
                        elif j>path[0] and j not in path:yield from visit(path+[j])
                return [p for i in range(9)for p in visit([i])]
            C={2:paths(2)}
            C[1]=[[{0:2,2:0}.get(j,j) for j in p]for p in C[2]]
            def solve(line):
                h=int(re.search(r'h=(\d+)',line)[1])
                answers=[]
                for step in (2,1):
                    wins=[]
                    for key,s in choices.items():
                        i,j,k=map(int,re.search(r'w_(\d),w_(\d)≥8 and w_(\d)≥1/2',s).groups())
                        v=[1]*9;v[i]=v[j]=3;v[k]=-1;v[h]+=1
                        assert sorted(v)==[-1,1,1,1,1,1,2,3,3]
                        minima=[min(sum(v[t]for t in p)for p in C[step]if len(p)==m)for m in range(5,10)]
                        assert all(len(p)>=5 for p in C[step])
                        assert minima[0]==5 and minima[2:]==[6,9,12]
                        if all(m**m*2**q>=10**m for m,q in enumerate(minima,5)):wins.append(key)
                        else:assert minima[1]==4
                    assert len(wins)==1
                    answers.append(wins[0])
                assert answers[0]!=answers[1]
                return answers[0]
        else:raise KeyError(a['name'])
        return ''.join(solve(line)for line in a['opening'])
    return check(spec)


def r54_paper(spec):
    """Independent check of polygon closure, using two-vector certificates for membership."""
    def check(a,details=False):
        from itertools import combinations
        from functools import lru_cache
        import re
        assert a["name"]=="hullchildren"
        M=re.findall(r"([JKL]) = \[(-?\d+),(-?\d+)\|(-?\d+),(-?\d+|t)\]/10",a["history"][0])
        assert len(M)==3
        keys={re.search(r"image under ([JKL])\.",opt)[1]:key for key,opt in a["options"].items()}
        assert set(keys)==set("JKL")
        unit=10**7
        origin=frozenset([(unit,0),(0,unit)])
        def det(u,v):return u[0]*v[1]-u[1]*v[0]
        @lru_cache(None)
        def inside(w,S):
            # Every point of a centrally symmetric polygon in the plane is in a
            # triangle from zero to one of its edges. Test all signed segments.
            if w in S or w==(0,0):return True
            for u,v in combinations(S,2):
                d=det(u,v)
                if d and abs(det(w,v))+abs(det(u,w))<=abs(d):return True
            return False
        def add(S,w):
            T=S|{w}
            return frozenset(u for u in T if not inside(u,T-{u}))
        result=""
        for clue in a["opening"]:
            t=int(re.search(r"t = (-?\d+)",clue)[1])
            maps={k:(int(x),int(y),int(z),t if r=="t" else int(r))for k,x,y,z,r in M}
            def image(k,u):
                x,y=u
                a1,a2,b1,b2=maps[k]
                A,B=a1*x+b1*y,a2*x+b2*y
                assert A%10==B%10==0
                return max((A//10,B//10),(-A//10,-B//10))
            @lru_cache(None)
            def options(S):
                possible={image(k,u) for u in S for k in maps}
                return {w for w in possible if not inside(w,S)}
            lengths={}
            for k in "JKL":
                w=image(k,(unit,0))
                assert w in options(origin)
                initial=add(origin,w)
                layer={initial:[w]}
                size=[]
                for step in range(1,7):
                    size.append(len(layer))
                    closed=[S for S in layer if not options(S)]
                    if closed:
                        lengths[k]=step
                        if details:
                            print(t,k,size,len(closed),layer[closed[0]],sorted(closed[0]))
                        break
                    if step<6:
                        layer={add(S,z):path+[z] for S,path in layer.items() for z in options(S)}
            assert sorted(lengths.values())==[5,6,6]
            result+=keys[min(lengths,key=lengths.get)]
        return result
    return check(spec)


def r54_paperc(spec):
    def check(spec):
        """Enumerate whole triangulations. Compute actual face distances and all contingent choices."""
        from functools import lru_cache
        import re
        import itertools
        @lru_cache(None)
        def ways(i,j):
            # A rooted dual subtree is encoded by height, diameter and all its internal chords.
            if j==i+1:
                return [(0,0,frozenset())]
            allways=[]
            for k in range(i+1,j):
                for h,d,X in ways(i,k):
                    for t,b,Y in ways(k,j):
                        allways.append((1+max(h,t),max(h+t,d,b),X|Y|{(i,j)}))
            return allways
        text="\n".join(spec["history"])
        assert "0 through 12" in text and "side (0,12)" in text
        packs={}
        for key in "UVW":
            group=re.search(key+r" forbids ([^.]+)\.",text)[1]
            packs[key]=set((int(i),int(j)) for i,j in re.findall(r"\((\d+),(\d+)\)",group))
            assert len(packs[key])==3
        menu={int(re.search(r"vertex (\d+)",s)[1]):k for k,s in spec["options"].items()}
        assert set(menu)=={5,6,7}
        profiles={}
        for k in sorted(menu):
            plans=[]
            for h,a,e in ways(0,k):
                for g,b,f in ways(k,12):
                    assert len(e|f)==10
                    plans.append((max(h+g,a,b),e|f))
            assert len(plans)=={5:1848,6:1764,7:1848}[k]
            assert min(x for x,c in plans)==6
            for label,bad in list(packs.items())+[("UV",packs["U"]|packs["V"]),("UW",packs["U"]|packs["W"])]:
                available=[(x,c) for x,c in plans if not (c&bad)]
                limit=min(x for x,c in available)
                cuts={j for x,c in available if x==limit for j in range(1,k)
                    if (j==1 or (0,j) in c) and (j==k-1 or (j,k) in c)}
                profiles[k,label]=(limit,cuts)
        ans=""
        for t in spec['opening']:
            other=re.fullmatch("After the commitment the notice will be U or ([VW])[.]",t)[1]
            best={k:max(profiles[k,k1][0] for k1 in ("U",other)) for k in menu}
            assert sorted(best.values())==[6,7,7]
            k=min(best,key=best.get)
            assert profiles[k,'U'+other][0]>best[k]
            assert not (profiles[k,'U'][1]&profiles[k,other][1])
            ans+=menu[k]
        return ans
    return check(spec)


def r54_paperd(spec):
    def ribbonquotient(spec):
        import re
        from collections import Counter
        from itertools import accumulate
        body=" ".join(spec["history"])
        words={name:tuple(map(int,w))for name,w in re.findall(r"\b([UVW]) = ([123]{8})",body)}
        assert len(words)==3 and "sum is below h" in body and "(−1)^(8−k)" in body
        assert len({tuple(sorted(w))for w in words.values()})==1
        assert len({tuple(sorted(tuple(sorted(t))for t in zip(w,w[1:]))) for w in words.values()})==1
        def partitions(w):
            acc=list(accumulate(w,initial=0))
            for mask in range(128):
                ends=[0]+[i for i in range(1,8) if mask&(1<<(i-1))]+[8]
                yield tuple(sorted(acc[j]-acc[i] for i,j in zip(ends,ends[1:])))
        counts={k:Counter(partitions(w))for k,w in words.items()}
        assert len({tuple(sorted((p,n)for p,n in c.items() if len(p) in (1,2,7,8)))for c in counts.values()})==1
        assert len({tuple(sorted(c.items()))for c in counts.values()})==3
        ans=""
        for op in spec["opening"]:
            h=int(re.fullmatch(r"The threshold for the basis specialization was set to h = (\d+)\.",op)[1])
            poly={}
            for key,parts in counts.items():
                z=Counter()
                for p,n in parts.items():
                    j=sum(x>=h for x in p)
                    z[len(p)-j,j]+=(-1)**(8-len(p))*n
                assert sum(abs(m)for m in z.values())==128
                poly[key]=z
            ok=[]
            for k,v in spec['options'].items():
                x,y=re.fullmatch(r"Identify the inputs ([UVW]) and ([UVW])\.",v).groups()
                if poly[x]==poly[y]:ok.append(k)
            correct,=ok
            ans+=correct
        return ans

    def separatedrows(spec):
        from itertools import product,combinations
        import re
        def ok(p,q):
            x,y=set(p),set(q)
            for a,b,c,d in combinations(sorted(x^y),4):
                if (a in x)==(c in x) and (b in x)==(d in x) and (a in x)!=(b in x):
                    return False
            return True
        def compatible(seq):
            return all(ok(a,b)for a,b in combinations(seq,2))
        text=" ".join(spec['history'])
        assert "1 through 9" in text
        rows=[re.search("Row "+row+r" offers ([0-9, ]+)\.",text)[1].split(", ") for row in ("I","II","III")]
        menu={k:re.fullmatch(r"Include the set (\d{4})\.",v)[1]for k,v in spec['options'].items()}
        ans=""
        for op in spec["opening"]:
            mark=re.fullmatch(r"The set already marked on the diagram is (\d{4})\.",op)[1]
            pool=[mark,*menu.values(),*sum(rows,[])]
            assert len(set(pool))==19 and all(len(set(p))==len(p)==4 and set(p)<=set("123456789")for p in pool)
            valid=[]
            for label,p in menu.items():
                assert ok(mark,p)
                def count(seq):
                    return sum(compatible((mark,p)+ss)for ss in product(*seq))
                assert all(count(q)>=2 for j in (1,2)for q in combinations(rows,j))
                if count(rows):
                    assert count(rows) in (2,3)
                    valid.append(label)
            k,=valid
            ans+=k
        return ans

    def uniformslab(spec):
        from fractions import Fraction as F
        import re
        body=" ".join(spec["history"])
        assert "L(t)=100+s t+70 t²" in body and "d=t E(t)/256" in body
        assert "(1+d)(x−1)²+(2+d)(1−x²)+(t L(t)/256)²" in body
        assert "f_t(x)+u(x²−1)−v x² ≥ 0" in body
        # At t=0 substitution gives -v at x=1 and derivative 2(u-v-2) there.
        v=0
        u=v+2
        ans=""
        for op in spec["opening"]:
            s=int(re.fullmatch(r"The recorded linear coefficient is s = (\d+)\.",op)[1])
            ok=[]
            for k,n in spec["options"].items():
                a,b,c=map(int,re.fullmatch(r"Take E\(t\)=(\d+)([+-]\d+)t\+(\d+)t²\.",n.replace("−","-")).groups())
                assert a>abs(b) and 0<c<70 and a+abs(b)+c<=175 and 100>abs(s)
                def test(t):
                    E=a+b*t+c*t*t
                    L=100+s*t+70*t*t
                    d=t*E/256
                    x=1+d
                    # Global minimum in x, since u=2, v=0 leave leading coefficient one.
                    val=(1+d)*(x-1)**2+(2+d)*(1-x*x)+(t*L/256)**2+u*(x*x-1)-v*x*x
                    assert val==(t/256)**2*(L**2-E**2) and abs(d)<1 and E>0 and L>0
                    return val>=0
                assert all(test(F(t))for t in (-1,0,1)) and a<100
                critical=F(b-s,2*(70-c))
                assert 0<abs(critical)<1
                if test(critical):
                    ok.append(k)
            key,=ok
            ans+=key
        return ans

    def delayedrubbling(spec):
        import re
        from itertools import combinations_with_replacement
        from functools import lru_cache
        body=" ".join(spec["history"])
        E=[tuple(map(int,ab.split("-")))for ab in re.search(r"undirected edges are ([0-9 -]+)\.",body)[1].split()]
        X=tuple(map(int,re.search(r"initial counts at 1 through 12 are ([0-9 ]+)\.",body)[1].split()))
        assert len(X)==12 and len(E)==15 and "pair {1,9}" in body and "end of move four" in body
        moves={}
        for i in range(1,13):
            nbrs=sorted(set().union(*(e for e in E if i in e))-{i})
            for j,k in combinations_with_replacement(nbrs,2):
                moves[j,k,i]=tuple(int(t==i)-int(t==j)-int(t==k)for t in range(1,13))
        @lru_cache(None)
        def steps(x):
            return {m:tuple(v+w for v,w in zip(x,delta))for m,delta in moves.items()
                    if x[m[0]-1]>=(1+(m[0]==m[1])) and x[m[1]-1]>=1}
        @lru_cache(None)
        def reach(x):
            # Breadth first through two moves. The demand is known before these moves.
            seen={x}
            for _ in range(2):
                seen.update({z for y in seen for z in steps(y).values()})
            assert all(min(z)>=0 for z in seen)
            return {i+1 for z in seen for i,k in enumerate(z) if k}
        ans=""
        for op in spec["opening"]:
            alt=set(map(int,re.fullmatch(r"The alternate pair in the record is \{(\d+),(\d+)\}\.",op).groups()))
            good=[]
            for label,v in spec["options"].items():
                first=tuple(map(int,re.fullmatch(r"Use the move \((\d+),(\d+)→(\d+)\)\.",v).groups()))
                y=steps(X)[first]
                future={m:reach(z)for m,z in steps(y).items()}
                assert {1,9,10,12}<=set().union(*future.values())
                a,b=({m for m,t in future.items()if goal<=t}for goal in ({1,9},alt))
                assert a and not a&b
                if b:
                    assert b=={(3,3,5)}
                    good.append(label)
            key,=good
            ans+=key
        return ans

    def check(spec):
        return {'ribbonquotient': ribbonquotient, 'separatedrows': separatedrows, 'uniformslab': uniformslab, 'delayedrubbling': delayedrubbling}[spec["name"]](spec)
    return check(spec)


def r54_papere(spec):
    def jointdeletion(spec):
        import re
        from itertools import combinations
        from functools import lru_cache
        from math import comb
        h=" ".join(spec["history"])
        parent=list(map(int,re.search(r"parents are ([0-9 ]+)\.",h)[1].split()))
        assert len(parent)==23 and all(0<=j<i for i,j in enumerate(parent,1))
        edges=tuple(enumerate(parent,1))
        V=set(range(24))
        N={v:set().union(*(e for e in edges if v in e))-{v}for v in V}
        W={10,12,15}
        assert all(len(N[v])==2 and sum(len(N[j])==1 for j in N[v])==1 for v in W)
        def dist(i,j):
            return 0 if i==j else 1+dist(parent[max(i,j)-1],min(i,j))
        assert all(dist(i,j)==4 for i,j in combinations(W,2))
        @lru_cache(None)
        def poly(E):
            if not E:
                return (1,)
            u,v=E[-1]
            a=list(poly(E[:-1]))
            b=poly(tuple(e for e in E if not (set(e)&{u,v})))
            a+=[0]*max(0,len(b)+1-len(a))
            for i,n in enumerate(b,1):
                a[i]-=n
            return tuple(a)
        ans=""
        for t in spec["opening"]:
            q=int(re.fullmatch(r"The spectral record specifies q = (\d+)\.",t)[1])
            def multiplicity(S):
                P=poly(tuple(e for e in edges if not (set(e)&S)))
                d=(24-len(S))//2
                # First nonzero Taylor term in the squared variable.
                return next(j for j in range(d+1)if sum(c*comb(d-i,j)*q**(d-i-j)for i,c in enumerate(P)if d-i>=j))
            assert multiplicity(set())==1 and not any(multiplicity({v})for v in W)
            ok=[]
            for key,line in spec["options"].items():
                S=set(map(int,re.fullmatch(r"Delete vertices (\d+) and (\d+)\.",line).groups()))
                assert len(S)==2 and S<=W
                if multiplicity(S)==1:ok.append(key)
            key,=ok
            ans+=key
        return ans

    def attainableslopes(spec):
        from fractions import Fraction as F
        import re
        h=" ".join(spec['history'])
        assert "0,1,2,3,4" in h and "degree at most three" in h and "Q(j) ≠ 0" in h
        y=list(map(int,re.search(r"values y are ([0-9,−]+) in",h)[1].replace("−","-").split(",")))
        # Use coefficients of P and Q directly, independently of the barycentric argument.
        def ev(i):
            return [1,i,i*i,i**3]
        def slope(i,a):
            j=[0,1,2*i,3*i*i]
            return j+[-x*y[i]-a*v for x,v in zip(j,ev(i))]
        values=[ev(i)+[-a*x for x in ev(i)]for i,a in enumerate(y)]
        def rank(rows):
            m=[list(map(F,r))for r in rows]
            i=0
            for j in range(8):
                pos=next((k for k in range(i,len(m)) if m[k][j]),None)
                if pos is None:
                    continue
                m[i],m[pos]=m[pos],m[i]
                for k in range(i+1,len(m)):
                    if m[k][j]:
                        a=m[k][j]/m[i][j]
                        m[k]=[x-a*v for x,v in zip(m[k],m[i])]
                i+=1
            return i
        # Over R, if no individual hyperplane contains the nullspace then a point avoids them all.
        def bad(rows):
            assert rank(rows)==len(rows)
            return {i for i in range(5) if rank(rows+[[0]*4+ev(i)])==len(rows)}
        ans=""
        for op in spec['opening']:
            c=F(re.fullmatch(r"The slope fixed at the left endpoint is c = ([−0-9]+)\.",op)[1].replace("−","-"))
            good=[]
            assert not bad(values+[slope(0,c)])
            for k,v in spec["options"].items():
                d=F(re.fullmatch(r"Use d = ([−0-9/]+)\.",v)[1].replace("−","-"))
                assert not bad(values+[slope(4,d)])
                holes=bad(values+[slope(0,c),slope(4,d)])
                assert not (holes&{0,4}) and len(holes)<=1
                if not holes:
                    good.append(k)
            k,=good
            ans+=k
        return ans

    def interlacegap(spec):
        from fractions import Fraction as F
        import re
        body=" ".join(spec["history"])
        assert "p(a,b)=x³−3a x+2b" in body and "every convex combination" in body
        ans=""
        for op in spec["opening"]:
            a,b=map(int,re.fullmatch(r"The recorded polynomial is p\((\d+),(\d+)\)\.",op).groups())
            ok=[]
            for k,v in spec['options'].items():
                c,d=map(int,re.fullmatch(r"Use p\((\d+),(\d+)\)\.",v).groups())
                assert min(a,b,c,d)>0 and a!=c
                def gap(t):
                    u,v=a+t*(c-a),b+t*(d-b)
                    return u**3-v**2
                assert all(gap(F(t,4))>0 for t in range(5))
                m=F(d-b,c-a)
                assert m>0
                # b-a^(3/2) has decreasing derivative, vanishing at this unique a.
                x=(2*m/3)**2
                t=(x-a)/(c-a)
                if not 0<t<1 or gap(t)>=0:ok.append(k)
            u,=ok
            ans+=u
        return ans

    def coefficientgrid(spec):
        from fractions import Fraction
        from itertools import product
        from math import prod
        import re
        body=" ".join(spec["history"])
        assert "(x+y+z−a)(x+y+z−b)(x+y−c)(y+z−d)(x+z−e)(x+z−f)" in body
        def numbers(seq):
            return tuple(map(int,seq.replace("−","-").split(",")))
        def grids(seq):
            return [numbers(s)for s in re.findall(r"\{([−0-9,]+)\}",seq)]
        Z,=grids(re.search(r"The third grid Z is ([^.]+)\.",body)[1])
        choices=grids(re.search(r"The choices for Y are ([^.]+)\.",body)[1])
        assert len(choices)==5
        constants={i:numbers(s)for i,s in re.findall(r"([UVW]) has \(([−0-9,]+)\)\.",body)}
        costs={}
        for key,v in spec["options"].items():
            X,=grids(v)
            for i,(a,b,c,d,e,f) in constants.items():
                counts=[]
                for Y in choices:
                    assert all(len(set(s))==len(s)==3 for s in (X,Y,Z))
                    terms=[]
                    for x,y,z in product(X,Y,Z):
                        n=(x+y+z-a)*(x+y+z-b)*(x+y-c)*(y+z-d)*(x+z-e)*(x+z-f)
                        den=prod(w-r for w,S in zip((x,y,z),(X,Y,Z))for r in S if r!=w)
                        terms.append(Fraction(n,den))
                    assert sum(terms)==20
                    counts.append(sum(t!=0 for t in terms))
                costs[key,i]=counts
        assert all(min(costs[k,'U'])==4 for k in spec['options'])
        ans=""
        for op in spec["opening"]:
            a,b=re.fullmatch(r"The admissible specializations are ([UVW]) and ([UVW])\.",op).groups()
            good=[]
            for k in spec['options']:
                s,t=({i for i,v in enumerate(costs[k,j])if v<=4} for j in (a,b))
                assert not s&t
                if s and t:good.append(k)
            key,=good
            ans+=key
        return ans

    def check(spec):
        return {'jointdeletion': jointdeletion, 'attainableslopes': attainableslopes, 'interlacegap': interlacegap, 'coefficientgrid': coefficientgrid}[spec["name"]](spec)
    return check(spec)


def r54_paperf(spec):
    def forestoffers(spec):
        import re
        from itertools import combinations
        graph={str(i)+str(j)for i,j in combinations(range(1,7),2)}
        h=" ".join(spec["history"])
        def deck(label,n):
            xs=re.search(re.escape(label)+r"(\d\d(?: \d\d)*)",h)[1].split()
            assert len(xs)==len(set(xs))==n and set(xs)<=graph
            return set(xs)
        first=deck("For color 1 the offer is ",8)
        second=deck("For color 2 it is ",10)
        offers={k:deck(k+" = ",10 if k in "MN" else 12)for k in "MNWXYZ"}
        assert "5, 4, 3 and 3" in h and "forest" in h
        def legal(edges):
            blocks=[{i}for i in '123456']
            for a,b in edges:
                s,t=(next(x for x in blocks if v in x) for v in (a,b))
                if s==t:return False
                blocks.remove(t)
                s.update(t)
            return True
        def moves(xs,n):
            return [frozenset(y)for y in combinations(xs,n)if legal(y)]
        assert not legal({'12','13','23'})and legal({'12','13','34'})
        ans=""
        for op in spec['opening']:
            k=re.fullmatch(r"The second letter of the M pair is ([XY])\.",op)[1]
            groups={'M':{'W',k},'N':set('XYZ')-{k}}
            accepted=[]
            for tag,line in spec['options'].items():
                a=set(re.fullmatch(r"Color (\d\d(?: \d\d){4})\.",line)[1].split())
                assert a<=first and legal(a) and len(a)==5 and len(a&second)==4
                safe={}
                for signal,ends in groups.items():
                    finish=set.intersection(*(offers[e]for e in ends))
                    lookup={}
                    for b in moves(second-a,4):
                        left=graph-a-b
                        allowed={c for c in moves(offers[signal]&left,3)
                                 if left-c<=finish and legal(left-c)}
                        if allowed:lookup[b]=allowed
                    assert lookup
                    safe[signal]=lookup
                common=safe['M'].keys()&safe['N'].keys()
                assert all(not safe['M'][b]&safe['N'][b]for b in common)
                if common:accepted.append(tag)
            key,=accepted
            ans+=key
        return ans

    def cosinechannels(spec):
        import re
        from fractions import Fraction as F
        h=" ".join(spec["history"]).replace("−","-")
        rows={k:tuple(map(F,(a,b,d)))for k,a,b,d in re.findall(r"([UVW]) = \((-?\d+),(-?\d+),(-?\d+)\)",h)}
        assert len(rows)==3 and "h+6" in h and "arithmetic mean" in h
        def windows(a,b,d,l,u):
            assert -6<=l<a<u<=6 and 0<b-a*a<(a-l)*(u-a)
            ts=((l,(b-l*a)/(a-l)),((u*a-b)/(u-a),u))
            ends=[]
            for v,w in ts:
                assert l<=v<a<w<=u
                p=(w-a)/(w-v)
                def value(k):return v**k*p+w**k*(1-p)
                assert 0<p<1 and (value(0),value(1),value(2))==(1,a,b)
                ends.append(value(3)-d)
            L,U=ends
            # PSD of both weighted order-one moment matrices is necessary.
            def psd(g):
                return (a-l)*(d+g-l*b)>=(b-l*a)**2 and (u-a)*(u*b-d-g)>=(u*a-b)**2
            assert L<U and psd(L) and psd(U) and not psd(L-1)and not psd(U+1)
            return L,U
        ans=""
        for t in spec['opening']:
            l=F(re.fullmatch(r"The lower endpoint is h = (-?\d+)\.",t.replace("−","-"))[1])
            w={k:windows(*v,l,l+6) for k,v in rows.items()}
            ok=[]
            for k,s in spec['options'].items():
                i,j,r=re.fullmatch(r"Require 2g_([UVW]) = g_([UVW]) \+ g_([UVW])\.",s).groups()
                assert len({i,j,r})==3
                if max(2*w[i][0],w[j][0]+w[r][0])<=min(2*w[i][1],w[j][1]+w[r][1]):
                    ok.append(k)
            gold,=ok
            ans+=gold
        return ans

    def interiorremainders(spec):
        from fractions import Fraction as F
        import re
        body=" ".join(spec["history"]).replace("−","-")
        blocks={k:tuple(map(int,(a,b,c))) for k,a,b,c in re.findall(
            r"([UVWZ]) = \((-?\d+),(-?\d+),(-?\d+)\)",body)}
        assert len(blocks)==4 and len(set(map(sum,blocks.values())))==1
        shifts=list(map(int,re.search(r"use the numbers ([-\d, ]+) respectively",body)[1].split(",")))
        assert sorted(shifts)==[-2,-1,1,2]
        ans=""
        for text in spec["opening"]:
            sign=int(re.fullmatch(r"The orientation is h = (-?1)\.",text.replace("−","-"))[1])
            ok=[]
            moments=set()
            for k,line in spec["options"].items():
                order=re.fullmatch(r"Use the order ([UVWZ] [UVWZ] [UVWZ] [UVWZ])\.",line)[1].split()
                assert set(order)==set(blocks)
                c=[]
                for b,s in zip(order,shifts):
                    x,y,z=blocks[b]
                    c.extend((x+sign*s,y,z-sign*s))
                # Evaluate the truncated-square kernel in terms of the raw quadrature weights.
                w=[0]*15
                for j,v in enumerate(c):
                    for offset,r in enumerate((-1,3,-3,1)):w[j+offset]+=v*r
                M=tuple(sum(b*i**n for i,b in enumerate(w))for n in range(5))
                assert M[:3]==(0,0,0) and M[3]>0
                moments.add(M)
                def K(x):
                    return sum(v*max(0,i-x)**2 for i,v in enumerate(w))
                assert min(K(F(i,4))for i in range(57))>=0
                low=0
                for j in range(14):
                    P,Q,T=[sum(v*i**n for i,v in enumerate(w)if i>j)for n in range(3)]
                    if P>0 and j*P<Q<(j+1)*P:
                        t=F(Q,P)
                        assert K(t)==T-Q*t
                        low=min(low,K(t))
                if low>=0:ok.append(k)
            assert len(moments)==1
            winner,=ok
            ans+=winner
        return ans

    def phaseobservations(spec):
        import re
        from itertools import product
        from collections import Counter
        h=" ".join(spec["history"])
        panels=re.search(r"panels at phases 1 through 7 in order are (.*?)\.",h)[1].split(", ")
        assert panels[3]=="the recorded panel" and "independent fair coin" in h
        sites='ABCDEFGHI'
        def report(state,tag):
            return sum(state[sites.index(i)]for i in tag)%2
        ans=""
        for t in spec["opening"]:
            names=panels[:]
            names[3]=re.fullmatch(r"The recorded panel is ([A-I]{4})\.",t)[1]
            assert all(len(set(name))==4 for name in names)
            tables={s:tuple(report(s,w)for w in names) for s in product((0,1),repeat=9)}
            ok=[]
            for k,s in spec["options"].items():
                tag=re.fullmatch(r"Erase the tag for ([A-I]{4})\.",s)[1]
                assert len(set(tag))==4
                hist=[Counter(),Counter()]
                for state,w in tables.items():hist[report(state,tag)][w]+=1
                for sub in hist:
                    projected=Counter()
                    for w,n in sub.items():projected[w[:6]]+=n
                    assert len(projected)==64 and set(projected.values())=={4}
                # If the tables match, a coupling using any common future phase path works forever.
                # If not, only six advances reveal the last value at horizon seven.
                if hist[0]==hist[1]:
                    ok.append(k)
                else:
                    assert any(hist[0][w]>hist[1][w]for w in hist[0])
            key,=ok
            ans+=key
        return ans

    def check(spec):
        return {'forestoffers': forestoffers, 'cosinechannels': cosinechannels, 'interiorremainders': interiorremainders, 'phaseobservations': phaseobservations}[spec["name"]](spec)
    return check(spec)


def r55_aopsa(spec,diagnostic=False):
    """Read visible openings, actions and middle premises only.

    check(card) recomputes the ordered decisions. check(card, diagnostic=True)
    additionally returns costs, witnesses, shortcut tests and a middle intervention.
    No data files or searches outside the four stated problems are used.
    """
    def check(a,diagnostic=False):
        from fractions import Fraction as F
        from functools import lru_cache
        from itertools import combinations,product
        from re import fullmatch,search,findall
        ctx='\n'.join(a.get('history',[])) or a.get('recap','')
        O=a['options']
        openings=a['opening']
        notes=[]
        def middle(before,after):
            if ctx:assert (before in ctx)!=(after in ctx)
            return after in ctx
        def best(cost):
            return ''.join(k for k,v in cost.items()if v==min(cost.values()))
        def fibers(p):
            u=fullmatch(r'At level 4 the fibers of B and ([IJ]) coincide\.',p)[1]
            alt=middle('applied once to AB','applied once to FH')
            lines=findall(r'([0-4]) \[([A-J,]+)\]',ctx) if ctx else list(enumerate(
                ['BFGH,CJ','ABCD,EFH','ABI,EFH','AE,DH','CDJ,FI,GH']))
            names='ABCDEFGHIJ'
            P=tuple(range(len(names)))
            def merge(v,i,j):
                x,y=sorted((v[i],v[j]))
                return tuple(x if t==y else t for t in v)
            def idx(word):return tuple(names.index(x)for x in word)
            assert [int(k)for k,_ in lines]==list(range(5))
            columns=[]
            for k,groups in lines:
                v=P
                for g in groups.split(','):
                    for t in g[1:]:v=merge(v,*idx(g[0]+t))
                columns.append(v)
            columns[4]=merge(columns[4],*idx('B'+u))
            @lru_cache(None)
            def moves(v):
                # Substitute identical polynomials, then collect the independent levels.
                L=columns
                for i,j in enumerate(v):
                    if i!=j:L=[merge(t,i,j)for t in L]
                return {(i,j):sum(t[i]==t[j] for t in L)for i,j in combinations(sorted(set(v)),2)
                        if sum(t[i]==t[j] for t in L)>=2}
            def apply(v,w):
                i,j=idx(w)
                assert tuple(sorted((v[i],v[j])))in moves(v)
                return merge(v,i,j)
            @lru_cache(None)
            def layers(v):
                # Each expansion adds an identity, so successive layers give exact proof lengths.
                W={v}
                out=[]
                while W:
                    out.append(len(W))
                    if any(z[8]==z[9] for z in W):return tuple(out)
                    W={merge(z,*edge) for z in W for edge in moves(z)}
                raise AssertionError('No continuation')
            def costs(prior):
                root=apply(P,prior)
                counts={}
                for k,w in O.items():
                    pair=fullmatch(r'Apply the lemma to ([A-J]{2})\.',w)[1]
                    assert moves(root)[tuple(sorted(root[x] for x in idx(pair)))]==2
                    v=apply(root,pair)
                    after=apply(v,'CJ')
                    counts[k]=layers(v)
                    assert len(counts[k])==1+len(layers(after))
                cost={k:len(s)for k,s in counts.items()}
                assert min(cost.values())==len(layers(root))-1
                return best(cost),counts
            label,sizes=costs('FH' if alt else 'AB')
            if diagnostic:
                other,edited=costs('AB'if alt else 'FH')
                notes.append(dict(layers=sizes,shared_second='CJ admissible and optimal after each',
                                  other_layers=edited,changed=other))
            return label
        def band(p):
            h=F(fullmatch(r'The perturbation uses δ=([+−]1/6)\.',p)[1].replace('−','-'))
            null=middle('w=q+δ(p−2) and','w=q and')
            if ctx:assert 'P(X)=X⁶+21X⁵+(150−3p)X⁴+(385−21p−2w)X³+(150−3p)X²+21X+1' in ctx
            bounds={k:tuple(map(int,fullmatch(r'Keep (\d+)q≤(\d+)p−(\d+)\.',w).groups())) for k,w in O.items()}
            def evaluate(d):
                tests={}
                failures={}
                for k,(den,j,l) in bounds.items():
                    b,c=F(j,den)+d,F(l,den)+2*d
                    # Both extremes in q are affine in p. Check coefficient
                    # positivity, original implication and lower end at p endpoints.
                    for r in (1,4):
                        q=F(j*r-l,den)
                        assert q>=F(r,2) and 0<b*r-c and 385-21*r-2*(b*r-c)>0
                        assert abs(d*(r-2))<=F(1,3)
                    # Every bound passes the full q interval at each integer p.
                    for r in (1,2,3,4):assert (b*r-c)**2<r**3
                    # Reciprocal cubic after t+1/t-7. Check exact identity at
                    # both ends of both parameters, affine in (r,w), on >6 t.
                    for r,u,t in product((1,4),(0,1),range(1,9)):
                        z=t+F(1,t)-7
                        P=t**6-21*t**5+(150-3*r)*(t**4+t*t)-(385-21*r-2*u)*t**3-21*t+1
                        assert F(P,t**3)==z**3-3*r*z+2*u
                    # Three distinct roots in z>-5 iff |w| < r^(3/2).
                    # The upper-end gap is strictly convex, with critical point x.
                    x=(2*b/3)**2
                    assert 1<x<4 and 2**2*4<5**2
                    tests[k]=27*c-4*b**3
                    if tests[k]<=0:
                        assert (b*x-c)**2>=x**3
                        failures[k]=(x,b,c)
                return ''.join(k for k,v in tests.items() if v>0),tests,failures
            label,test,fail=evaluate(0 if null else h)
            if diagnostic:
                other,_,_=evaluate(h if null else 0)
                evidence={}
                if fail:
                    # Disjoint failure intervals. Each p probes at most one loser.
                    cut=F(7,5) if h<0 else F(7,3)
                    assert len(fail)==2 and min(fail.values())[0]<cut<max(fail.values())[0]
                    for k,(x,b,c) in fail.items():
                        assert (b*cut-c)**2<cut**3
                        at=next(t for t in (F(4,3),F(3,2),F(5,2),F(16,7))if (b*t-c)**2>t**3)
                        evidence[k]=(str(at),str((b*at-c)**2-at**3))
                notes.append(dict(tests={k:str(v)for k,v in test.items()},integer_domain='all pass',
                                  separated_counterexamples=evidence,changed=other))
            return label
        @lru_cache(None)
        def tile(S):
            # Bit r*7+c means a remaining cell. Its first bit forces
            # the top left corner of the next tile in any covering.
            if not S:return {(0,0):1}
            x=S&-S
            r,c=divmod(x.bit_length()-1,7)
            D={}
            for block,v,h,right,down in ((129,1,0,0,1),(3,0,1,1,0),(387,0,0,1,1)):
                t=x*block
                if c+right>6 or r+down>6 or S&t!=t:continue
                for (i,j),n in tile(S^t).items():
                    k=(i+v,j+h)
                    D[k]=D.get(k,0)+n
            return D
        def cuts(p):
            alt=middle('The other fixed hole is (6,5).','The other fixed hole is (1,4).')
            def cells(w):return [(int(i),int(j))for i,j in findall(r'\((\d),(\d)\)',w)]
            def evaluate(extra):
                records={}
                for k,w in O.items():
                    holes=cells(p)+cells(w)+[extra]
                    assert len(holes)==len(set(holes))==5
                    active=[(i,j)for i,j in product(range(1,8),repeat=2) if (i,j)not in holes]
                    assert len(active)==44 and sum((-1)**(i+j)for i,j in active)==0
                    masks=sum(1<<((i-1)*7+j-1)for i,j in active)
                    v,h=[sum(abs(sum((-1)**(i+j)for i,j in active if (i,j)[axis]<=t))
                             for t in range(1,7))for axis in [0,1]]
                    D=tile(masks)
                    assert v+h==10 and all(i>=v and j>=h for i,j in D)
                    assert D.get((v+2,h)) and D.get((v,h+2)) and any(i+j==22 for i,j in D)
                    records[k]=dict(tight=D.get((v,h),0),vertical_only=D[v,h+2],
                                    horizontal_only=D[v+2,h],bound=(v,h))
                return ''.join(k for k,row in records.items()if row['tight']),records
            label,counts=evaluate((1,4) if alt else (6,5))
            if diagnostic:
                other,edited=evaluate((6,5)if alt else (1,4))
                notes.append(dict(counts=counts,other_counts=edited,changed=other))
            return label
        def moment(p):
            u=int(fullmatch(r'The extra position is u=(\d+)\.',p)[1])
            alt=middle('Positions 0,1,5,7,8,9,10 together','Positions 0,1,5,7,8,9,6 together')
            def evaluate(extra):
                U={0,1,5,7,8,9,extra,u}
                assert len(U)==8
                collisions={}
                for k,w in O.items():
                    a,m=map(int,fullmatch(r'Record the entries (\d+)D_i−(\d+)f_i\.',w).groups())
                    witnesses=[]
                    for i in sorted(U):
                        T=sorted((j-i)%17 for j in U if 1<=(j-i)%17<=8)
                        for size in range(1,len(T)+1):
                            for S in combinations(T,size):
                                if a*sum(S)!=m*size:continue
                                assert size==4
                                # A realizable pair of rankings, with the same
                                # higher known ranks, differing only across the block.
                                B=[(i+d)%17 for d in S]
                                tail=sorted(U-{i}-set(B))+sorted(set(range(17))-U)
                                def vector(rank_order):
                                    rank={x:u for u,x in enumerate(rank_order)}
                                    H=[[d for d in range(1,9)if rank[(x+d)%17]>rank[x]]for x in range(17)]
                                    return [len(s)for s in H],[a*sum(s)-m*len(s)for s in H]
                                f,x=vector([i]+B+tail)
                                g,y=vector(B+[i]+tail)
                                assert f!=g and x==y
                                witnesses.append((i,S))
                    collisions[k]=witnesses
                # If two rankings disagree at their first misplaced rank,
                # one position loses a nonempty subset of higher neighbors.
                return ''.join(k for k,v in collisions.items()if not v),collisions
            label,coll=evaluate(6 if alt else 10)
            if diagnostic:
                other,edited=evaluate(10 if alt else 6)
                notes.append(dict(collisions=coll,other_collisions=edited,changed=other))
            return label
        actions={'At':fibers,'The perturbation':band,'One fixed':cuts,'The extra':moment}
        labels=[next(fn for key,fn in actions.items()if p.startswith(key))(p)for p in openings]
        assert len(labels)==2
        if diagnostic:return (''.join(labels) if all(len(s)==1 for s in labels)else tuple(labels)),notes
        assert all(len(s)==1 for s in labels)
        return ''.join(labels)
    return check(spec,diagnostic=diagnostic)


def r55_aopsb(spec):
    """Check only visible data. An internal premise can also be changed in the text.
    With diagnostic=True return local tests, witnesses and distances to the edit.
    """
    def check(a,diagnostic=False):
        from fractions import Fraction as F
        from itertools import combinations
        from re import fullmatch,search
        ctx='\n\n'.join(a.get('history',[])) or a.get('recap','')
        actions=a['options']
        logs=[]
        opening=a['opening']
        def chord(main,prior):
            t=int(fullmatch(r'The intermediate index is t=(\d+)\.',main)[1])
            out={}
            for key,w in actions.items():
                s=int(fullmatch(r'Start with radius (\d+) at t\.',w)[1])
                required={t-s,t,t+s}
                assert 0<t-s<t<t+s<17 and prior not in required
                assert 0<=t-s-1<t-s+1<=17  # common legal second radius
                # Every reached interior index must have a supporting pair.
                # A closed support suffices by the maximum principle, even if
                # some indices in the support need not actually be reached.
                cost={};witness={}
                for extra in range(4):
                    # Lower bound 3+extra-1 rules out any further subset at cost <=5.
                    for E in combinations(sorted(set(range(1,17))-required),extra):
                        S=required|set(E)|{0,17}
                        cheap=prior in S and prior-4 in S and prior+4 in S
                        c=3+extra-int(cheap)
                        if c>5:continue
                        route={t:s}
                        if cheap:route[prior]=4
                        for j in sorted(S-{0,17}-route.keys()):
                            v=next((u for u in range(1,min(j,17-j)+1)if {j-u,j+u}<=S),None)
                            if v is None:break
                            route[j]=v
                        else:
                            cost[c]=1+cost.get(c,0)
                            witness[c]=route
                b=min(cost)
                # Replay the cheapest plan as obligations and drop surplus nodes.
                seen=set()
                stack=[t]
                while stack:
                    j=stack.pop()
                    if j in (0,17)or j in seen:continue
                    seen.add(j)
                    v=witness[b][j]
                    stack.extend((j-v,j+v))
                assert len(seen)-int(prior in seen and witness[b][prior]==4)==b
                out[key]=(b,cost,witness[b])
            if diagnostic:logs.append(out)
            return ''.join(k for k,z in out.items()if z[0]==min(x[0]for x in out.values()))
        def geometry(main,side):
            # Signed position of W and the BC/12 offset from W.
            base=fullmatch(r'Take W to be the midpoint of (BZ|ZC)\.',main)[1]
            a=F(1 if base=='ZC' else -1,2)+F(1 if side=='C' else -1,6)
            x=a*a
            def realize(m,mag):
                # Invert the two ratios, construct P, and check both actual circles.
                w=mag if a>0 else -mag
                y=m*m
                assert 0<m<1 and 0<mag<1 and a*w>0
                z=(w-a)/(1-a*w)
                U2=4*(1+y)/(1+y*z*z)
                u=-z*U2/4
                v=m*(4-z*z*U2)/4
                E=1/m-m
                assert abs(z)<1 and U2>4 and 0<v and u*u+v*v+E*v==1
                p2=(u-1)**2+v*v
                q2=(u+1)**2+v*v
                assert 4*p2==U2*(1+z)**2 and 4*q2==U2*(1-z)**2
                D=(u-a)**2+v*v
                qx=a+(x-1)*(u-a)/D
                qy=(x-1)*v/D
                assert qy<0 and qx*qx+qy*qy+E*qy==1
                O1=((a-1)/2,(1+a)*(u-1)/(2*v))
                O2=((a+1)/2,(a-1)*(u+1)/(2*v))
                def dist2(O,P):return (O[0]-P[0])**2+(O[1]-P[1])**2
                R1,R2=dist2(O1,(a,0)),dist2(O2,(a,0))
                assert R1==dist2(O1,(-1,0))==dist2(O1,(qx,qy))
                assert R2==dist2(O2,(1,0))==dist2(O2,(qx,qy))
                assert R1*(1-w)**2==R2*(1+w)**2
                kx,ky=[((1+w)*s-(1-w)*r)/(2*w)for r,s in zip(O1,O2)]
                t=(a+w)/(1+a*w)
                assert kx==(1+a*w)/(2*w) and ky==m*(1-t*kx)
                rx=t*(1+y)/(1+y*t*t)
                ry=m*(1-t*rx)
                assert rx**2+ry**2+E*ry==1 and (rx,ry)!=(u,v)
                assert (rx-a)**2+ry**2==D*ry/v
                # Power sign of K determines the order once the ray is fixed.
                H=1+x*y-(2-x+y)*w*w
                assert rx/kx>0 and (rx/kx<1)==(H>0)
                return H
            hits={}
            signs=[]
            for key,w in actions.items():
                den,n,l,j=map(int,fullmatch(r'Retain (\d+)w²≤(\d+)\+(\d+)a²−(\d+)m²\.',w).groups())
                D=lambda y:n+l*x-j*y
                assert den>0 and j>0 and F(1,4)<D(1)/den<D(0)/den<1
                # F compares the full cap with the sharp upper bound.
                A=j
                B=den*x+j*(2-x)-D(0)
                C=den-(2-x)*D(0)
                val=lambda y:(A*y+B)*y+C
                for y in (F(0),F(1,2),F(1)):
                    assert val(y)==den*(1+x*y)-(2-x+y)*D(y)>0
                h=max(F(0),min(F(1),-B/(2*A)))
                assert realize(F(1,2),F(1,2))>0
                if val(h)>0:
                    hits[key]=(str(h),str(val(h)))
                    continue
                # F''>0 and F(1/2)>0 force all failures to one side of 1/2.
                signs.append((A+B)>0)
                # Produce a strictly failing configuration of rational coordinates.
                found=False
                for m in (F(1,2),F(5,6),F(1,4)):
                    y=m*m
                    if val(y)>=0:continue
                    for d in range(1,160):
                        # Largest allowed magnitude with denominator d.
                        lo,hi=0,d
                        while hi-lo>1:
                            mid=(hi+lo)//2
                            if den*mid*mid<=D(y)*d*d:lo=mid
                            else:hi=mid
                        z=F(lo,d)
                        if (2-x+y)*z*z>1+x*y:
                            assert den*z*z<=D(y) and realize(m,z)<0
                            hits[key]=('failure',str(m),str(z))
                            found=True
                            break
                    if found:break
                assert found
            assert sorted(signs)==[False,True]
            if diagnostic:logs.append(hits)
            return ''.join(k for k,v in hits.items()if v[0]!='failure')
        if opening[0].startswith('The intermediate'):
            premise='The midpoint estimate already proved has center {} and radius 4.'
            before,after=premise.format(4),premise.format(13)
            fn,values=chord,(4,13)
        else:
            premise='Place I on the chord at distance BC/12 from W toward {}.'
            before,after=premise.format('C'),premise.format('B')
            fn,values=geometry,('C','B')
        if ctx:assert ctx.count(before)+ctx.count(after)==1
        chosen=values[int(after in ctx)]
        y=[fn(p,chosen)for p in opening]
        assert len(y)==2 and all(len(k)==1 for k in y)and y[0]!=y[1]
        if diagnostic:
            old,new=(after,before)if after in ctx else (before,after)
            return ''.join(y),dict(edit=(old,new),distance=(ctx.index(old),len(ctx)-ctx.index(old)-len(old))if ctx else None,analysis=logs)
        return ''.join(y)
    return check(spec)


def r55_aopsc(spec):
    """Verify the two endpoints independently of the answer and evidence fields.
    MIDDLES records each additional intervention, diagnostic mode checks the witnesses.
    """
    MIDDLES={
        'chordrecord':['The measured fraction is ξ=S′X′/S′T′.','The measured fraction is ξ=T′X′/S′T′.'],
        'reflectedtip':['The reference point Y is C.','The reference point Y is B.'],
        'splitremainder':['The coefficient t is +3.','The coefficient t is −3.']
    }

    def check(a,diagnostic=False):
        from fractions import Fraction as F
        from itertools import permutations,product
        from functools import lru_cache
        from math import comb
        from re import fullmatch
        ctx='\n\n'.join(a.get('history',[])) or a.get('recap','')
        actions=a['options']
        opening=a['opening']
        logs=[]
        def record(main,end):
            lo,hi=map(F,fullmatch(r'It is known only that (\d+/\d+)≤ξ≤(\d+/\d+)\.',main).groups())
            # The contact is the midpoint of BC, dividing S'T' in ratio t²:1.
            def invert(u,v):
                return 1/v,1/u
            L,U=lo/(1-lo),hi/(1-hi)
            if end=='T':L,U=invert(L,U)
            assert F(1,4)<L<1<U<4
            # Coordinates in (1, sqrt(3)) units. Divide each squared ratio by 12.
            def norm(A,B):
                return (A[0]-B[0])**2+3*(A[1]-B[1])**2
            def chord(t,kind):
                c=t/2
                sig=t*t
                D=sig-t+1
                assert L<=sig<=U and F(1,5)<c<min(1,sig)
                S=((1+sig)/2,F(0))
                T=tuple(u*(1+sig)/(2*sig) for u in (c,c))
                X=tuple((i+j*sig)/(1+sig)for i,j in zip(S,T))
                assert X==((1+c)/2,c/2)
                center=((2*c+1)/4,(2*c*c+c)/(12*c))
                assert norm(center,X)==D/12
                assert (X[0]-center[0])*(S[0]-T[0])+3*(X[1]-center[1])*(S[1]-T[1])==0
                assert lo**2<=norm(X,S if end=='S' else T)/norm(S,T)<=hi**2
                H=(3*c*c/D,(1-c)*c/D)
                M=(c*c/sig,c*c/sig)
                N=(c,F(0))
                assert all(norm(center,P)==D/12 for P in (H,M,N))
                f=norm(H,dict(X=X,M=M,N=N)[kind])/D
                g=lambda u:(u-F(1,2))/(u*u-u+1)
                assert f==dict(X=(sig-1)/(2*D),M=g(t),N=g(1/t))[kind]**2
                return f
            # g(u)=(u-1/2)/(u²-u+1) has derivative sign 3/4-(u-1/2)².
            # The stationary point lies at u²=1+sqrt(3)/2, strictly irrational.
            def rising(v):
                return v<=1 or 4*(v-1)**2<3
            good=''
            note={}
            for key,text in actions.items():
                kind=fullmatch(r'Use the ratio H′([XMN])′/r\.',text)[1]
                l,h=invert(L,U) if kind=='N' else (L,U)
                if kind!='X' and rising(l)==rising(h):
                    good+=key
                    note[key]=('monotone',str(l),str(h))
                    assert chord(F(10,11),kind)!=chord(F(11,10),kind)
                else:
                    u,v=(F(10,11),F(11,10)) if kind=='X' else (F(5,4),F(3,2))
                    if kind=='N':u,v=1/u,1/v
                    assert u!=v and chord(u,kind)==chord(v,kind)
                    note[key]=('collision',str(u),str(v))
            if diagnostic:logs.append(note)
            return good
        def tip(main,e):
            side=fullmatch(r'Place X on M([BC]) with MX=1/5\.',main)[1]
            s=1 if side=='C' else -1
            # For each ratio a=AD/DB, put b=(1-a)/(1+a), h=sqrt(1-x²).
            # The forced coordinates are A=(a*x,a*h), P=(x,-b*h).
            good=''
            note={}
            for key,text in actions.items():
                m,n=map(int,fullmatch(r'Set AD:DB to (\d+):(\d+)\.',text).groups())
                ratio=F(m,n)
                k=1/(1+ratio)
                b=2*k-1
                assert 0<ratio<1 and 0<b<1
                # Verify the converse distance and angle identities as polynomial
                # identities of degree <=4 at five distinct rational arguments.
                for j in range(-2,3):
                    x=F(j,3)
                    h2=1-x*x
                    D=(1-k)*(x-1)
                    E=(1-k)*(x+1)
                    S=1-k # height divided by h
                    DB=(D+1)**2+S*S*h2
                    EC=(E-1)**2+S*S*h2
                    BP=(x+1)**2+b*b*h2
                    assert DB==(D-x)**2+(S+b)**2*h2
                    assert EC==(E-x)**2+(S+b)**2*h2
                    assert BP*(E*E+S*S*h2)==4*DB*E*E
                # E=(1-k)(1+x)>0 for |x|<1. Both angle cosines are positive.
                g,q=2*ratio+b,2*ratio-1
                A,B,C=g*g-q*q,2*q,F(13,10)-g*g
                delta=B*B-4*A*C
                assert A>0 and delta>0
                flags=[]
                for sign in (-1,1):
                    # Exact sign of alpha+beta*z at z=(-B+sign*sqrt(delta))/(2A).
                    def value(alpha,beta):
                        u=2*A*alpha-B*beta
                        v=sign*beta
                        if u*v>=0:return (u+v>0)-(u+v<0)
                        w=u*u-v*v*delta
                        return ((w>0)-(w<0))*(1 if u>0 else -1)
                    assert value(1,1)>0 and value(1,-1)>0
                    # V=b²+(1-b²)z² after reducing z² by A z²+B z+C=0.
                    f=b*b-(1-b*b)*C/A
                    d=-(1-b*b)*B/A
                    radial=value(f-F(2,5),d)<=0
                    outer=value(f+F(1,25)-F(7,20),d-F(2*s*e,5))>=0
                    flags.append((radial,outer))
                # Removing any one distance condition admits a construction.
                assert all(any(col) for col in zip(*flags))
                z2=(F(2,5)-b*b)/(1-b*b)
                assert 0<z2<1 and F(2,5)+F(1,25)>F(7,20) # choose s*x<0
                assert [u for u,v in flags]==[True,False]
                if any(u and v for u,v in flags):good+=key
                note[key]=flags
            if diagnostic:logs.append(note)
            return good
        def split(main,t):
            s=int(fullmatch(r'The coefficient s is ([+−]1)\.',main)[1].replace('−','-'))
            def add(*terms):
                return {k:sum(q.get(k,0) for q in terms)for k in set().union(*terms)}
            def mul(*terms):
                ret={(0,0,0):1}
                for term in terms:
                    if isinstance(term,int):term={(0,0,0):term}
                    new={}
                    for u,j in ret.items():
                        for v,h in term.items():
                            key=tuple(m+n for m,n in zip(u,v))
                            new[key]=new.get(key,0)+j*h
                    ret=new
                return ret
            x,y,z=[{k:1}for k in sorted(set(permutations((1,0,0))),reverse=True)]
            p=add(x,y,z)
            q=add(mul(x,y),mul(y,z),mul(z,x))
            r=mul(x,y,z)
            H=add(mul(2,p,p,p,p,p),mul(-11,p,p,p,q),mul(12,p,q,q),mul(13,p,p,r),mul(-12,q,r))
            # Check F independently by clearing 4*Pi in (3), before taking the square.
            pi=mul(add(x,y),add(y,z),add(z,x))
            terms=[]
            for u,v,w in ((x,y,z),(y,z,x),(z,x,y)):
                d=add(u,v,mul(-1,w))
                terms.append(mul(2,d,d,w,add(v,w),add(w,u)))
            terms.append(mul(pi,add(mul(-2,q),mul(x,x),mul(y,y),mul(z,z))))
            assert add(*terms)==H
            W=add(mul(s,y,add(mul(3,x,x),mul(4,z,z),mul(-3,x,y),mul(-4,z,y))),
                  mul(2*t,x,z,add(z,mul(-1,x))))
            poly=add(mul(29,p,H),mul(-1,W,W))
            seq=sorted(poly)
            assert len(seq)==28 and all(sum(k)==6 for k in seq)
            index={k:i for i,k in enumerate(seq)}
            start=tuple(poly[k]for k in seq)
            pairs=[(0,1),(1,2),(0,2)]
            maps={}
            for i,j in permutations(range(3),2):
                rows=[]
                for u,k in enumerate(seq):
                    for h in range(k[i]+1):
                        w=list(k)
                        w[i]-=h
                        w[j]+=h
                        rows.append((u,index[tuple(w)],comb(k[i],h)))
                maps[i,j]=rows
            def child(V,i,j):
                out=[0]*len(seq)
                for u,v,h in maps[i,j]:out[v]+=h*V[u]
                return tuple(out)
            @lru_cache(None)
            def possible(V,d):
                if min(V)>=0:return True
                return d>0 and any(possible(child(V,i,j),d-1) and possible(child(V,j,i),d-1)
                                 for i,j in pairs)
            depth={}
            for key,text in actions.items():
                u,v=fullmatch(r'Compare ([xyz]) with ([xyz]) first\.',text).groups()
                i,j='xyz'.index(u),'xyz'.index(v)
                assert i!=j
                sub=[child(start,i,j),child(start,j,i)]
                depth[key]=tuple(next(d for d in range(6) if possible(V,d))for V in sub)
                assert min(depth[key])>=2
            best=1+min(map(max,depth.values()))
            good=''.join(k for k,v in depth.items() if max(v)==best-1)
            def fixed(V,order):
                if min(V)>=0:return True
                if not order:return False
                i,j=order[0]
                return fixed(child(V,i,j),order[1:]) and fixed(child(V,j,i),order[1:])
            assert not any(fixed(start,w)for w in product(pairs,repeat=best))
            if diagnostic:
                def tree(V,d):
                    if min(V)>=0:return '.'
                    assert d>0
                    for label,(i,j) in zip('XYZ',pairs):
                        left,right=child(V,i,j),child(V,j,i)
                        if possible(left,d-1) and possible(right,d-1):
                            return label+'('+tree(left,d-1)+','+tree(right,d-1)+')'
                    raise AssertionError('impossible continuation')
                logs.append(dict(depth=depth,best=best,fixed_lists_failed=3**best,
                                 witness=tree(start,best)))
            possible.cache_clear()
            return good
        if opening[0].startswith('It is known only'):
            before,after=('The measured fraction is ξ='+u+'′X′/S′T′.' for u in 'ST')
            fn,values=record,'ST'
        elif opening[0].startswith('Place X'):
            before,after=('The reference point Y is '+u+'.' for u in 'CB')
            fn,values=tip,(1,-1)
        else:
            before,after=('The coefficient t is '+u+'3.' for u in '+−')
            fn,values=split,(3,-3)
        if ctx:assert ctx.count(before)+ctx.count(after)==1
        chosen=values[int(after in ctx)]
        y=[fn(p,chosen)for p in opening]
        assert len(y)==2 and all(len(k)==1 for k in y)and y[0]!=y[1]
        if diagnostic:
            old,new=(after,before)if after in ctx else (before,after)
            return ''.join(y),dict(edit=(old,new),distance=(ctx.index(old),len(ctx)-ctx.index(old)-len(old))if ctx else None,analysis=logs)
        return ''.join(y)
    return check(spec)


def r55_aopsd(spec,diagnostic=False):
    """Read the visible state. Diagnostic mode also verifies lifted positive witnesses."""
    MIDDLES={
        'rootledger':['The center is h=0.','The center is h=1.'],
        'passingpairs':['The second block lasts 471 passes.','The second block lasts 1539 passes.'],
        'middleunit':['The last term leaves remainder 27 modulo 64.','The last term leaves remainder 43 modulo 64.'],
        'productline':['The right endpoint is v=3.','The right endpoint is v=7/2.']
    }

    def check(a,diagnostic=False):
        from fractions import Fraction as F
        from math import gcd
        from re import fullmatch
        ctx='\n\n'.join(a.get('history',[])) or a.get('recap','')
        actions=a['options']
        opening=a['opening']
        logs=[]
        def ledger(main,h):
            j=int(fullmatch(r'The exponent is j=(\d+)\.',main)[1])
            degree=(1,1,2)
            # The conjugate pair has sum 3 and product 1. Shift both by t.
            def moment(r,t):
                u,v=2,3+2*t
                for _ in range(r):
                    u,v=v,(3+2*t)*v-(1+3*t+t*t)*u
                return (1+t)**r,(2+t)**r,u
            dot=lambda v,w:sum(x*y for x,y in zip(v,w))
            m=moment(j,-h)
            good=''
            note={}
            for key,text in actions.items():
                t=int(fullmatch(r'Retain the sum ∑ᵢ\(xᵢ\+(\d+)\)²\.',text)[1])
                f=moment(2,t)
                # Primitive integral kernel of the degree and the exact sum.
                v=[degree[i-1]*f[i-2]-degree[i-2]*f[i-1]for i in range(3)]
                g=gcd(gcd(*v[:2]),v[2])
                v=[u//g for u in v]
                assert dot(v,degree)==dot(v,f)==0 and gcd(gcd(*v[:2]),v[2])==1
                n=8//gcd(8,dot(v,m))
                plus=[n*max(0,u)for u in v]
                minus=[n*max(0,-u)for u in v]
                record=lambda q:(dot(q,degree),dot(q,m)%8,dot(q,f))
                assert plus!=minus and record(plus)==record(minus)
                assert all((i*dot(m,v))%8 for i in range(1,n))
                threshold=dot(plus,degree)
                assert threshold>=10 and abs(plus[2]-minus[2])>=5
                if threshold>25:good+=key
                if diagnostic:
                    # Independent finite check through the claimed first collision.
                    seen=set()
                    stop=False
                    for d in range(1,threshold+1):
                        for c in range(d//2+1):
                            for b in range(d-2*c+1):
                                r=record((d-b-2*c,b,c))
                                if r in seen:
                                    assert d==threshold
                                    stop=True
                                seen.add(r)
                    assert stop
                    note[key]=(threshold,plus,minus)
            if diagnostic:logs.append(note)
            return good
        def pairs(main,r):
            way=fullmatch(r'The second block runs (clockwise|counterclockwise)\.',main)[1]
            t=936+(r if way=='clockwise' else -r)
            N=4020
            g=gcd(N,t)
            assert t%2==1 and N%(2*g)==0
            good=''
            note={}
            for key,text in actions.items():
                k=int(fullmatch(r'Keep the entries χ\(i\)\+χ\(i\+(\d+)\)\.',text)[1])
                assert k%2==1
                D=gcd(g,k)
                # A difference must alternate after D steps. Even-seat total
                # kills a single alternating component, but need not kill two.
                assert (k//D)%2==(t//D)%2==1 and N%(2*D)==0
                if D==1:
                    good+=key
                else:
                    assert D<g
                    def witness(mark):
                        return tuple(int(i==mark)if i%2==0 else int((i+D)%(2*D)!=mark)
                                     for i in range(2*D))
                    B,C=witness(0),witness(2)
                    assert B!=C and sum(B[::2])==sum(C[::2])==1
                    for w in (B,C):
                        assert sum(w)==D
                        assert all(w[i]+w[(i+s)%(2*D)]==1 for i in range(2*D)for s in (t,k))
                note[key]=(t,g,D)
            if diagnostic:logs.append(note)
            return good
        def unit(main,last):
            first=int(fullmatch(r'The first term leaves remainder (\d+) modulo 64\.',main)[1])
            N,m=3030,1010
            assert first%2==last%2==1 and N==3*m
            # First departure from v_{i+1}=v_i+2 strictly before m-1
            # forces v_m <= 2i+1. This covers both a small and a large jump.
            assert max(2*i+1 for i in range(m-1))<2021 and 2*m+1==2021
            def ends(w,k):
                x,y=w,k
                for _ in range(m-1):
                    x,y=(8*y-x)%64,x
                z,b=w+k,k
                for _ in range(N-m-1):
                    z,b=(z+8*b)%64,z
                return x,z
            A,C=ends(1,0)
            B,D=ends(0,1)
            det=A*D-B*C
            assert det%2==A%2==C%2==1
            def closed(x,y,r,j):
                return (r**j*(1+8*(j-1))*x+8*r**(j-1)*y)%64
            for w,k in ((1,0),(0,1)):
                assert ends(w,k)==(closed(w,k,-1,m-1),closed(k+w,k,1,N-m-1))
            # An actual positive lift of any viable modular junction.
            def lift(w,k):
                vals=[0]*(N+1)
                x,y=w,k
                vals[m]=k<<(2*m)
                for i in range(m-1,-1,-1):
                    vals[i]=x<<(2*i)
                    x,y=8*y-x,x
                x,y=w+k,k
                for j in range(1,N-m+1):
                    vals[m+j]=x<<(N-m-j)
                    x,y=x+8*y,x
                assert all(2*vals[j+2]==vals[j+1]+4*vals[j]for j in range(N-1))
                base=[1<<(N+64)]*2
                for j in range(N-1):
                    s=base[-1]+4*base[-2]
                    assert s%2==0
                    base.append(s//2)
                assert base[0]%64==base[N]%64==base[m]%(1<<(2*m+6))==0
                q=1+max(0,max((-x)//y for x,y in zip(vals,base)))
                arr=[x+q*y for x,y in zip(vals,base)]
                assert min(arr)>0
                assert all(2*arr[j+2]==arr[j+1]+4*arr[j]for j in range(N-1))
                assert (arr[0]%64,arr[N]%64)==ends(w,k)
                assert arr[m]%(1<<(2*m+6))==k<<(2*m)
            good=''
            note={}
            for key,text in actions.items():
                u=int(fullmatch(r'Require u≡(\d+) modulo 32\.',text)[1])
                assert 0<u<32 and u%2==1
                k=2*u
                # At either endpoint alone one can always choose an odd w.
                L=[w for w in range(1,64,2)if (A*w+B*k-first)%64==0]
                R=[w for w in range(1,64,2)if (C*w+D*k-last)%64==0]
                assert len(L)==len(R)==1 and L[0]%16==R[0]%16
                if L==R:good+=key
                if diagnostic:
                    for w in set(L+R):lift(w,k)
                    note[key]=(k,L,R)
            if diagnostic:
                # t_i=2^i a_i satisfies t_{i+2}=t_{i+1}+8t_i. Eliminate t_1.
                # This proof needs no assumption on the first change of valuation.
                F=[0,1]
                for _ in range(N-1):
                    F.append(F[-1]+8*F[-2])
                assert all(x%2 for x in F[1:])
                assert 8*(F[N]*F[m-1]-F[m]*F[N-1])==(-8)**m*F[N-m]
                assert (-8)**m==1<<N
                for start in range(1,64,2):
                    for end in range(1,64,2):
                        h=(pow(F[N],-1,64)*(F[m]*end+F[N-m]*start))%64
                        assert h==(49*start+33*end)%64
                        w=((D*start-B*end)*pow(det,-1,64))%64
                        assert (A*w+B*h)%64==start and (C*w+D*h)%64==end
                # Fix a_0 exactly and solve for a positive a_1, then run the original recurrence.
                modulus=1<<(N+6)
                t1=((last<<N)-8*F[N-1]*first)*pow(F[N],-1,modulus)%modulus
                assert t1%2==0
                vals=[first,(t1 or modulus)//2]
                for _ in range(N-1):
                    z=vals[-1]+4*vals[-2]
                    assert z>0 and z%2==0
                    vals.append(z//2)
                assert vals[-1]%64==last and vals[m]%(1<<(2*m+1))==0
                odd=(vals[m]>>(2*m+1))%32
                assert odd%2 and good==''.join(k for k,v in actions.items()if v==f"Require u≡{odd} modulo 32.")
                logs.append(dict(matrix=[[A,B],[C,D]],tests=note,endpoints=(first,last),odd=odd))
            return good
        def line(main,v):
            u=F(fullmatch(r'The left endpoint is u=([0-9/]+)\.',main)[1])
            h=(u+v)/2
            K=(3*h*h+4*h-9)/16
            lo,hi=F(5,4),F(2)
            Q=lambda s:s*(s-1)/2
            good=''
            note={}
            for key,text in actions.items():
                m,n,d=map(int,fullmatch(r'Keep the bound p≥\((\d+)s−(\d+)\)/(\d+)\.',text).groups())
                T=lambda s:(m*s-n)/d
                # Verify each proposed line globally by exact cubic Bernstein
                # coefficients of d(3s-2)(L(s)-T(s)) on rational subintervals.
                f=lambda s:d*s*s*(s-1)-(3*s-2)*(m*s-n)
                df=lambda s:d*(3*s*s-2*s)-6*m*s+3*n+2*m
                grid=[F(j,36)for j in range(45,73)]
                assert grid[0]==lo and grid[-1]==hi
                for l,r in zip(grid,grid[1:]):
                    z=(r-l)/3
                    assert min(f(l),f(l)+z*df(l),f(r)-z*df(r),f(r))>=0
                p=lambda s:max(Q(s),T(s))
                assert all(p(s)+(s-h)**2>=K for s in (lo,hi))
                # Completing the square proves a uniform lower bound.
                val=(m*h-n)/d-F(m*m,4*d*d)
                assert val>=K-F(1,8)
                if val>=K:
                    good+=key
                    note[key]=('sufficient',str(val),str(K))
                else:
                    # This branch is never inferred solely from a weak bound.
                    candidates=(F(j,b)for b in range(1,13)for j in range(b,2*b+1))
                    x=next(s for s in candidates if lo<s<hi and p(s)+(s-h)**2<K)
                    assert Q(x)<=p(x)<=x*x/4 and p(x)>=T(x)
                    assert x*x*(x-1)/(3*x-2)>p(x)
                    note[key]=('witness',str(x),str(p(x)))
            if diagnostic:logs.append(note)
            return good
        if opening[0].startswith('The exponent'):
            before,after=('The center is h='+u+'.' for u in '01')
            fn,values=ledger,(0,1)
        elif opening[0].startswith('The second block'):
            before,after=('The second block lasts '+u+' passes.' for u in ('471','1539'))
            fn,values=pairs,(471,1539)
        elif opening[0].startswith('The first term'):
            before,after=('The last term leaves remainder '+u+' modulo 64.' for u in ('27','43'))
            fn,values=unit,(27,43)
        else:
            before,after=('The right endpoint is v='+u+'.' for u in ('3','7/2'))
            fn,values=line,(F(3),F(7,2))
        if ctx:assert ctx.count(before)+ctx.count(after)==1
        chosen=values[int(after in ctx)]
        y=[fn(p,chosen)for p in opening]
        assert len(y)==2 and all(len(k)==1 for k in y)and y[0]!=y[1]
        if diagnostic:
            old,new=(after,before)if after in ctx else (before,after)
            return ''.join(y),dict(edit=(old,new),distance=(ctx.index(old),len(ctx)-ctx.index(old)-len(old))if ctx else None,analysis=logs)
        return ''.join(y)
    return check(spec,diagnostic=diagnostic)


def r55_aopse(spec):
    """Visible-state derivation with exact witnesses. Pass diagnostic=True to inspect the two endpoints."""
    MIDDLES={
        'prefixroute':['Take the offset r=19.','Take the offset r=10.'],
        'squarefit':['Use the order (D,E)=(B,C).','Use the order (D,E)=(C,B).'],
        'loggap':['The second coefficient is k=−7.','The second coefficient is k=3.']
    }

    def check(a,diagnostic=False):
        from fractions import Fraction as F
        from itertools import combinations
        from math import isqrt
        from re import fullmatch
        from functools import lru_cache
        ctx='\n\n'.join(a.get('history',[])) or a.get('recap','')
        actions=a['options']
        opening=a['opening']
        logs=[]
        @lru_cache(None)
        def extremal(L):
            # Track the last seven selections. Include zero in the witness
            # while computing the unrestricted optimum for a rigorous bound.
            states={0:()}
            for j in range(L):
                nxt={}
                for mask,v in states.items():
                    for b in (0,1):
                        if b and any(mask&(1<<(n-1))for n in (2,5,7)):continue
                        w=v+(j,)if b else v
                        code=((mask<<1)+b)%128
                        if code not in nxt or (-len(w),w)<(-len(nxt[code]),nxt[code]):
                            nxt[code]=w
                states=nxt
            V=min(states.values(),key=lambda x:(-len(x),x))
            assert V[0]==0 and all(j-i not in (2,5,7)for i,j in combinations(V,2))
            assert 10<=L<=19 and len(V)==(6 if L==15 else (L+2)//3)
            return V
        def prefix(main,r):
            u=int(fullmatch(r'The central size is u=(\d+)\.',main)[1])
            tests={}
            for key,text in actions.items():
                d=int(fullmatch(r'Start with progressions of step (\d+)\.',text)[1])
                rows=[]
                for n in (u-r,u+r):
                    m=(n+2)//3+7
                    sets=[extremal(len(range(t,n,d))) for t in range(d)]
                    cap=sum(map(len,sets))
                    if cap>m:
                        # This constructs an actual positive coefficient list
                        # disproving the stronger assertion for this step.
                        sums=sorted(t+d*j for t,V in enumerate(sets)for j in V)[:m+1]
                        coeff=[v-u for u,v in zip(sums,sums[1:])]
                        assert sums[0]==0 and sum(coeff)<n and len(coeff)==m and min(coeff)>0
                        assert all(v-w not in (2*d,5*d,7*d)for w,v in combinations(sums,2))
                    rows.append((n,cap,m,cap<=m))
                tests[key]=rows
            # Each size taken separately supports two proofs.
            assert all(sum(z[i][-1] for z in tests.values())==2 for i in (0,1))
            assert all(any(row[-1]for row in rows)for rows in tests.values())
            if diagnostic:logs.append(tests)
            return ''.join(k for k,rows in tests.items()if all(w[-1]for w in rows))
        def square(main,orientation):
            side=fullmatch(r'The point X is nearer to ([BC])\.',main)[1]
            e=(1 if side=='C' else -1)*orientation
            # Work after reflecting the second order. t = u times BH.
            good=''
            tests={}
            for key,text in actions.items():
                s=F(fullmatch(r'Take the side length (\d+/\d+)\.',text)[1])
                u=1/s-1
                assert 1<u<2 and u*u/4<1
                def distance(t):
                    return ((t-u/2)/(1+u)-F(e,14))**2+F(1,4)/(1+u)**2
                def tests_at(t):
                    assert 0<t<u and t*(u-t)<1
                    # Compute center by homothety and verify side lengths.
                    x,y=t/u,1/u
                    oa=((1-s)*x+s/2,(1-s)*y-s/2)
                    assert oa[1]==s/2 and oa[0]==(t+F(1,2))*s
                    assert distance(t)==(oa[0]-F(1,2)-F(e,14))**2+oa[1]**2
                    b2=(1-x)**2+y*y
                    c2=x*x+y*y
                    return b2*u<=u,c2*u+u<=F(11,4),distance(t)>=F(1,11)
                # Deleting any single test leaves every proposed length possible.
                for j,t in enumerate((F(1,1000),u-F(1,1000),u/2)):
                    assert tests_at(t)==tuple(i!=j for i in range(3))
                # The two endpoints are u-sqrt(a) and sqrt(b).
                a=u*u-1
                b=F(11,4)*u-u*u-1
                assert u*u/4<=min(a,b)<=max(a,b)<u*u
                # Outward rational enclosures. Squared deviation about a fixed
                # center is convex, so its maximum is at an endpoint.
                def radical(r):
                    D=10**7
                    m=isqrt(r.numerator*D*D//r.denominator)
                    assert F(m,D)**2<=r<F(m+1,D)**2
                    return F(m,D),F(m+1,D)
                i,j=radical(a)
                l,r=radical(b)
                upper=max(distance(x)for x in (u-i,u-j,l,r))
                lower=max(distance(x)for x in (u-i,l))
                assert lower<=upper and int(1000*lower)==int(1000*upper)
                trial=next((t for t in (F(3,8),F(8,9),u-i,l)if all(tests_at(t))),None)
                if trial is not None:
                    assert distance(trial)<=upper
                    good+=key
                    tests[key]=('witness',str(trial if orientation>0 else u-trial))
                else:
                    assert upper<F(1,11)
                    tests[key]=('upper',str(upper))
            if diagnostic:logs.append(tests)
            return good
        def gap(main,k):
            h=int(fullmatch(r'The first coefficient is h=(−?\d+)\.',main)[1].replace('−','-'))
            tests={}
            for key,text in actions.items():
                i,j=map('UVW'.index,fullmatch(r'Use the bound D≤([UVW]{2})\.',text)[1])
                assert i!=j
                rows=[]
                for q in (0,1):
                    def H(u,v):
                        x=[0]*3
                        x[i]=u
                        x[j]=v
                        x[3-i-j]=-u-v
                        s,t=x[q:q+2]
                        return F((h*s+k*t)**2+(2*s+4*t)**2,17)
                    # X=0, Y=0 and Z=0 all pass both tests.
                    assert all(H(u,v)>=abs(u*v)for u,v in ((0,1),(1,0),(1,-1)))
                    a,b=H(1,0),H(0,1)
                    assert min(a,b)>0
                    cross=H(1,1)-a-b
                    margin=4*a*b-(abs(cross)+1)**2
                    if margin>=0:
                        rows.append(('sufficient',str(289*margin)))
                    else:
                        # Minimize the offending quadratic at v=1.
                        u=-(cross+(1 if cross>=0 else -1))/(2*a)
                        assert H(u,1)<abs(u)
                        # A concrete positive scale for which the exact hyperbolic
                        # product violates the estimate: tanh(z/2)>=z/(2+z) for z>=0.
                        scale=F(1)
                        while 4*abs(u)/((2+scale*abs(u))*(2+scale))<=H(u,1):
                            scale/=2
                        assert u!=0 and u!=-1
                        rows.append(('violating retained gaps',str(scale*u),str(scale)))
                tests[key]=rows
            assert all(sum(rows[i][0]=='sufficient' for rows in tests.values())==2 for i in (0,1))
            assert all(any(row[0]=='sufficient' for row in rows)for rows in tests.values())
            if diagnostic:logs.append(tests)
            return ''.join(c for c,rows in tests.items()if all(v[0]=='sufficient'for v in rows))
        if opening[0].startswith('The central size'):
            before,after=('Take the offset r='+u+'.'for u in ('19','10'))
            fn,values=prefix,(19,10)
        elif opening[0].startswith('The point X'):
            before,after=('Use the order (D,E)=('+u+').' for u in ('B,C','C,B'))
            fn,values=square,(1,-1)
        else:
            before,after=('The second coefficient is k='+u+'.'for u in ('−7','3'))
            fn,values=gap,(-7,3)
        if ctx:assert ctx.count(before)+ctx.count(after)==1
        chosen=values[int(after in ctx)]
        y=[fn(p,chosen)for p in opening]
        assert len(y)==2 and all(len(k)==1 for k in y)and y[0]!=y[1]
        if diagnostic:
            old,new=(after,before)if after in ctx else (before,after)
            return ''.join(y),dict(edit=(old,new),distance=(ctx.index(old),len(ctx)-ctx.index(old)-len(old))if ctx else None,analysis=logs)
        return ''.join(y)
    return check(spec)


def r55_hlea(spec):
    """Mathematical checks for the paired HLE adaptations. No draft keys or predictions are read."""
    from fractions import Fraction as Q
    from functools import lru_cache
    from itertools import combinations, permutations, product
    import re


    MIDDLE = {
        "contrastwiring": ("The wiring list is 321465.", "The wiring list is 425163."),
        "panelbalance": ("The score for panel 1235 is −29/280.", "The score for panel 1235 is −22/280."),
        "signalrotation": ("The sign lookup order is 123456.", "The sign lookup order is 135462."),
        "pondcalendar": ("From guide 6 the destinations are 158.", "From guide 6 the destinations are 178.")
    }


    def unique(keys):
        key, = keys
        return key


    def check(a):
        name = a["name"]
        hist = "\n".join(a.get("history",())) or a.get("recap","")
        if not hist:
            raise ValueError("The two middle settings give opposite answers. History is required.")
        original, alternate = MIDDLE[name]
        assert hist.count(original) + hist.count(alternate) == 1
        opts = a["options"]
        assert len(opts)==len(set(opts.values()))==3
        return "".join(DISPATCH[name](x,hist,opts) for x in a["opening"])


    def match(pattern,line):
        m = re.fullmatch(pattern,line)
        assert m, line
        return m.groups()


    def digits(s):
        return tuple(map(int,s))


    def dot(a,b):
        return sum(x*y for x,y in zip(a,b))


    @lru_cache(None)
    def tilted_variance(a,b):
        # A direct precision solve on the five sampled coordinates. No path invariant used.
        w=(a,3,3,3,b)
        diff=[tuple(int(j==i)-int(j==i+1)for j in range(5))for i in range(4)]
        matrix=[[Q(int(i==j)+sum(row[i]*row[j]for row in diff))for j in range(5)]+[Q(w[i])]
                for i in range(5)]
        for j in range(5):
            pivot=matrix[j][j]
            assert pivot>0
            matrix[j]=[e/pivot for e in matrix[j]]
            for i in range(5):
                if i!=j:
                    matrix[i]=[u-matrix[i][j]*v for u,v in zip(matrix[i],matrix[j])]
        return 282-dot(w,w)+dot(w,[row[-1]for row in matrix])


    @lru_cache(None)
    def component_signs(a,b,u,v):
        # Simultaneous covariance matching for all subsets of a path.
        # Use the oriented incidence rows to recover the covariance matrix.
        rows=[tuple(int(i==j)-int(i+1==j)for j in range(5))for i in range(4)]
        def cov(w,indices,sgns):
            mat=[w]+[tuple(s*x for x in rows[i])for i,s in zip(indices,sgns)]
            # The T,T entry accounts for all paths, including those not tilted.
            return [[282 if i==j==0 else dot(x,y)for j,y in enumerate(mat)]for i,x in enumerate(mat)]
        for k in range(5):
            for indices in combinations(range(4),k):
                target=cov((a,3,3,3,b),indices,[1]*k)
                ok=any(cov((u,3,3,3,v),indices,h)==target for h in product((-1,1),repeat=k))
                if k<4:
                    assert ok
                else:
                    delta=abs(tilted_variance(a,b)-tilted_variance(u,v))
                    assert delta==(0 if ok else Q(4,55))
                    return ok


    def wiring(opening,hist,opts):
        p=digits(unique(re.findall(r"The wiring list is ([1-6]{6})\.",hist)))
        assert sorted(p)==list(range(1,7))
        ref=match(r"The reference uses left weights ([24]{6}) and right weights ([24]{6})\.",opening)
        def unpack(words):
            u,v=map(digits,words)
            assert all(z.count(2)==3 for z in [u,v]) and dot(u+v,u+v)+18*9==282
            return tuple((u[i],v[j-1])for i,j in enumerate(p))
        base=unpack(ref)
        yes=[]
        ds=set()
        for label,line in opts.items():
            words=match(r"Choose endpoint strings ([24]{6}) for L and ([24]{6}) for R\.",line)
            ds.add(sum(a!=b for a,b in zip("".join(ref),"".join(words))))
            cand=unpack(words)
            verdict=[component_signs(a,b,u,v)for (a,b),(u,v)in zip(base,cand)]
            assert all(verdict[:2])
            assert sorted(tilted_variance(*pair)for pair in base)==sorted(tilted_variance(*pair)for pair in cand)
            if all(verdict):
                yes.append(label)
        assert len(ds)==1
        return unique(yes)


    def cost(T,t):
        return Q(t,T*(T+1))*(Q(3,2)if T>2*t else 1)


    @lru_cache(None)
    def ledgers(prefix,base,obs):
        # Enumerate all tail completions and record the set of measurements actually met.
        panels=("469","1235","2789","2349")
        masks=[]
        for tail in set(permutations((1,1,2,2,3,3))):
            z=(0,)+prefix+tail
            pred=[]
            for i,p in enumerate(panels):
                entries=[z[j] for j in digits(p)]
                pred.append(base-sum(cost(4,t)for t in entries)if i%2 else sum(entries))
            masks.append((sum(1<<i for i in range(4)if obs[i]==pred[i]),z[1:]))
        assert len(masks)==90
        return masks


    def ledger(opening,hist,opts):
        n=int(match(r"The count for panel 469 is (\d)\.",opening)[0])
        m=int(unique(re.findall(r"The score for panel 1235 is −(\d+)/280\.",hist)))
        assert "2789" in hist and "2349" in hist and "−43/280" in hist
        t=2 if "one with (T,t) equal to (6,2)" in hist else 3
        base=sum(Q(1,T+1)for T in [7,6,4])-cost(6,t)-cost(4,1)
        assert base==Q(9,28)
        all_masks={}
        for label,line in opts.items():
            triple=tuple(map(int,match(r"Set the first three counts to \((\d),(\d),(\d)\)\.",line)))
            assert sorted(triple)==[1,2,3]
            all_masks[label]=ledgers(triple,base,(n,-Q(m,280),9,-Q(43,280)))
        def possible(mask):
            return [z for z,rows in all_masks.items()if any((m&mask)==mask for m,a in rows)]
        for i in range(4):
            assert len(possible(1<<i))==3
            assert len(possible(15^(1<<i)))>=2
        winner=unique(possible(15))
        assert sum(m==15 for m,a in all_masks[winner])==2
        return winner


    @lru_cache(None)
    def audit(h,g):
        # Direct expected payoffs for each of 720 pure permutations, then a separate
        # one-cycle check. Each frequency-preserving mixture is convex in these gains.
        inds=tuple(range(6))
        rule=tuple(x//2 for x in h)
        def sum_payoff(p,d):
            return sum(g[i][j]+h[i]*d[j]for i,j in enumerate(p))
        base=sum_payoff(inds,rule)
        assert base==12==max(sum_payoff(inds,d)for d in product((-1,1),repeat=6))
        assert sum_payoff(inds,(1,)*6)==sum_payoff(inds,(-1,)*6)==0
        failures=[]
        mins={k:10**5 for k in range(2,7)}
        for p in permutations(inds):
            d=sum_payoff(p,rule)-base
            changed=[i for i in inds if p[i]!=i]
            m=len(changed)
            assert d>=0
            if d<4*m:
                failures.append((m,p))
            if changed:
                i=changed[0]
                orbit={i}
                while p[i] not in orbit:
                    i=p[i]
                    orbit.add(i)
                if len(orbit)==m:
                    mins[m]=min(mins[m],d)
        assert mins[2]==9 and mins[3]==13
        m,p=min(failures)
        assert m==min(k for k,v in mins.items()if v<4*k)
        return m,tuple(mins.values())


    def signal(opening,hist,opts):
        positive=digits(match(r"The entries marked positive on the sign card are ([1-6]{3})\.",opening)[0])
        order=digits(unique(re.findall(r"The sign lookup order is ([1-6]{6})\.",hist)))
        assert sorted(order)==list(range(1,7))
        h=tuple(2 if j in positive else -2 for j in order)
        rows=[list(map(int,v.split())) for v in hist.splitlines()if re.fullmatch(r"\d+( \d+){5}",v)]
        assert len(rows)==6 and all(row[i]==0 for i,row in enumerate(rows))
        if "Increase g(4,1) from 19 to 20." in hist:
            assert rows[3][0]==19
            rows[3][0]+=1
        size,mins=audit(h,tuple(map(tuple,rows)))
        tests={label:int(match(r"Test deviations up to size (\d)\.",s)[0])for label,s in opts.items()}
        assert sorted(tests.values())==[4,5,6]
        return unique(z for z,k in tests.items()if size==k)


    def pond(opening,hist,opts):
        pairs=tuple(map(digits,match(r"The two possible reports name the lane pairs (\d\d) and (\d\d)\.",opening)))
        edges={int(i):digits(v)for i,v in re.findall(r"(\d) → (\d{3})",hist)}
        edges[6]=digits(unique(re.findall(r"From guide 6 the destinations are (\d{3})\.",hist)))
        assert len(edges)==8 and len({i for pair in pairs for i in pair})==4
        # A chronological count, including feeding from the basket as a transfer.
        free,basket,meals=10,0,0
        for time in range(1,33):
            if time in (5,10,15,20,27):
                free-=1
                basket+=1
            if time in (22,24,26,28):
                basket-=1
                meals+=1
            if time in (10,20,30,32):
                free-=1
                meals+=1
            assert 0<=basket<=4 and free+basket+meals==10
            if time==28:
                assert (free,basket,meals)==(3,1,6)
        assert (free,basket,meals)==(1,1,8)
        deadline=48 if "minute 48" in hist else 47
        assert 32+15<=deadline<34+15
        # Enumerate strategies (first destination, second after report 0, second after
        # report 1). Last moves are forced. Revealing the report before the first move
        # is explicitly checked and may not be used to select among the starts.
        yes=[]
        for label,line in opts.items():
            x=int(match(r"Start at guide (\d)\.",line)[0])
            robust=[]
            for u in edges[x]:
                for v,w in product(edges[u],repeat=2):
                    if all(t in edges[z]for pair,z in zip(pairs,(v,w))for t in pair):
                        robust.append((u,v,w))
                        assert v!=w
            for pair in pairs:
                assert any(all(t in edges[v]for t in pair)for u in edges[x]for v in edges[u])
            if robust:
                yes.append(label)
        return unique(yes)


    DISPATCH=dict(contrastwiring=wiring,panelbalance=ledger,signalrotation=signal,pondcalendar=pond)
    return check(spec)


def r55_hleb(spec):
    """Content-driven checks for four adapted HLE pairs."""
    from fractions import Fraction as Q
    from itertools import combinations, permutations, product
    from functools import lru_cache
    from math import factorial
    import re


    MIDDLES={
        "twinbalance":("The column states in display order are 1302.","The column states in display order are 0312."),
        "mirrorclosure":("The second required reflection has index 7.","The second required reflection has index 6."),
        "cornerbudget":("The exponents q on the negative and positive sides are 6 and 12 respectively.","The exponents q on the negative and positive sides are 12 and 6 respectively."),
        "weekdayinterview":("The last interview falls on day 2.","The last interview falls on day 3.")
    }
    MIDDLE=MIDDLES


    def only(seq):
        x,=seq
        return x


    def check(a):
        name=a["name"]
        opts=a["options"]
        h="\n".join(a.get("history",[]))or a.get("recap","")
        assert sum(h.count(v)for v in MIDDLES[name])==1
        assert len(opts)==len(set(opts.values()))==3
        return "".join(DISPATCH[name](x,h,opts)for x in a["opening"])


    def order(s):
        z=list(map(int,s))
        assert sorted(z)==list(range(4))
        return z


    def response(x,h,opts):
        rows=order(only(re.findall(r"row states in display order are (\d{4})\.",x)))
        cols=order(only(re.findall(r"column states in display order are (\d{4})\.",h)))
        assert "01,10,12,21,23,31" in h
        rates=list(map(int,only(re.findall(r"19, *650, *400, *392, *8, *8",h)).split(",")))
        mult=3 if "Multiply all transition rates" in h else 1
        I=range(4)
        J=list(product(I,repeat=2))
        q=[[0]*4 for i in I]
        for edge,k in zip((1,10,12,21,23,31),rates):
            i,j=divmod(edge,10)
            q[i][j]=mult*k
            q[i][i]-=mult*k
        assert all(sum(r)==0 for r in q)
        assert all(sum(p*q[i][j]for i,p in enumerate([650,19,19,19]))==0 for j in I)
        # Independently propagate the joint observable by the 16-state backward generator.
        # Cayley-Hamilton gives agreement at all t from these first 16 Taylor coefficients.
        vec=[int(i<2 and j<2)for i,j in J]
        jets=[]
        for _ in J:
            jets.append(vec)
            vec=[sum(q[i][k]*vec[4*k+j]+q[j][k]*vec[4*i+k]for k in I)for i,j in J]
        yes=[]
        pool=set()
        for key,line in opts.items():
            D=[list(map(int,z.split()))for z in line.removeprefix("Add the array ").removesuffix(".").replace("−","-").split("/")]
            assert len(D)==4 and all(len(r)==4 and sum(r)==0 for r in D)
            assert all(sum(c)==0 for c in zip(*D))
            H=[D[rows.index(i)][cols.index(j)]for i,j in J]
            pool.add(tuple(sorted(H)))
            assert min(H)>-4
            scores=[sum(a*b for a,b in zip(w,H))for w in jets]
            assert scores[:2]==[0,0]
            if not any(scores):
                assert all(H[4*i+j]==-H[4*j+i]for i,j in J)
                yes.append(key)
            else:
                assert scores[2]!=0
        assert len(pool)==1
        return only(yes)


    def multiply(i,j):
        return ((i%12)+(j%12 if i<12 else -(j%12)))%12+12*((i//12)^(j//12))


    @lru_cache(None)
    def complete(a,b,c):
        # Actual multiplication in the group instead of the difference-set reduction.
        G=set(range(24))
        def free(S):
            return all(multiply(i,j)not in S for i in S for j in S)
        forced={12+a,12+b,c}
        assert len(forced)==3 and free(forced)
        partial=block_rot=block_ref=0
        good=[]
        for u in set(range(1,12))-{c}:
            for i,j in combinations(set(range(12,24))-forced,2):
                S=forced|{u,i,j}
                if not free(S):
                    continue
                partial+=1
                possible=[k for k in G-S if free(S|{k})]
                block_rot+=not any(k<12 for k in possible)
                block_ref+=not any(k>=12 for k in possible)
                if not possible:
                    gen=set(S)
                    while True:
                        old=len(gen)
                        gen|={multiply(w,v)for w in gen for v in gen}
                        if old==len(gen):break
                    good.append((S,gen==G))
        assert partial>1 and block_ref>=1 and all(yes for S,yes in good)
        return partial,block_rot,block_ref,good


    def mirrors(x,h,opts):
        a=int(only(re.findall(r"first required reflection has index (\d+)",x)))
        b=int(only(re.findall(r"second required reflection has index (\d+)",h)))
        tests={key:complete(a,b,int(only(re.findall(r"Retain rotation (\d+)\.",line))))for key,line in opts.items()}
        assert any(r>0 and t>0 and not z for w,r,t,z in tests.values())
        return only(key for key,(w,r,t,z)in tests.items()if z)


    @lru_cache(None)
    def critical(p,q):
        # Rescaled degree-seven polynomial evaluated on 8 distinct points in [0,1].
        # The value bound and integrated remainder have matched exponents.
        a=Q(2*p+q,15)
        assert a>1 and Q(15,2)*a-Q(q,2)==p
        mat=[[Q(i,7)**j for j in range(8)]for i in range(8)]
        for j in range(8):
            assert mat[j][j]!=0
            for i in range(j+1,8):
                rate=mat[i][j]/mat[j][j]
                mat[i]=[u-rate*v for u,v in zip(mat[i],mat[j])]
        # A single fixed smooth nonnegative bump has width r^a, height r^p.
        # Its squared derivative integral scales by height^2 * width^(1-16).
        assert 2*p+(1-16)*a==-q
        def prove(k):
            return k<9 and all(p-j*a>0 for j in range(k+1))
        def refute(k):
            # Bumps on the geometric sequence 8^(-n) do not interact on [r/2,2r].
            return p-k*a<=0
        assert all(prove(k)!=refute(k)for k in range(8))
        largest=max(k for k in range(8)if prove(k))
        assert largest<7 and refute(largest+1) and prove(4)
        return largest


    def corner(x,h,opts):
        def exponents(s):
            return tuple(map(int,only(re.findall(r"sides are (\d+) and (\d+) respectively",s))))
        bounds=[critical(p,q)for p,q in zip(exponents(x),exponents(h))]
        choices={key:int(only(re.findall(r"through derivative (\d+)\.",line)))for key,line in opts.items()}
        return only(key for key,k in choices.items()if all(k<=s for s in bounds)and any(k+1>s for s in bounds))


    def interview(x,h,opts):
        days=set(range(7))
        d=int(only(re.findall(r"first interview falls on day (\d)",x)))
        e=int(only(re.findall(r"last interview falls on day (\d)",h)))
        neg="negation of each entire implication" in h
        def asked(card,t):
            truth={i for i in days if (str(i)not in card)!=neg}
            return {i for i in days if (i in truth)==(t==i)}
        mids=[asked(card,0)for card in ("025","014","456")]
        ends=[asked(card,e)for card in ("123","235")]
        assert all(card in h for card in ("025","014","456","123","235"))
        def split(U,v):
            return (U&v,U-v)
        def feasible(U):
            # Enumerate the three-node subtrees, permitting distinct last tests on the two reports.
            loc=[]
            ok=[]
            for i,q in enumerate(mids):
                pieces=split(U,q)
                if max(map(len,pieces))<=2:
                    loc.append(i)
                for p,r in product(ends,repeat=2):
                    leaves=split(pieces[0],p)+split(pieces[1],r)
                    if max(map(len,leaves))<=1:
                        ok.append(i)
            assert loc
            return set(ok)
        yes=[]
        for key,line in opts.items():
            first=asked(only(re.findall(r"Ask card (\d{3})\.",line)),d)
            assert sorted(map(len,split(days,first)))==[3,4]
            a,b=map(feasible,split(days,first))
            assert (a or b)and not (a&b)
            if a and b:
                yes.append(key)
        return only(yes)


    DISPATCH=dict(twinbalance=response,mirrorclosure=mirrors,cornerbudget=corner,weekdayinterview=interview)
    return check(spec)


def r55_hlec(spec):
    """Recompute the four HLE decisions directly from public conditions."""
    from itertools import product, permutations, combinations
    from collections import Counter, defaultdict
    from fractions import Fraction as Q
    from functools import lru_cache
    import re

    MIDDLES={
        "socketlayers":("The upper layer occupies CENPWY.","The upper layer occupies ADLNUY."),
        "creasesteps":("The outside contour has 48 edges.","The outside contour has 45 edges."),
        "affineleaves":("The correction polynomial is a + ac + bce + ae.","The correction polynomial is b + bc + ace + ce."),
        "cyclicbraids":("The second block is ababAB.","The second block is babaBA.")
    }
    MIDDLE=MIDDLES


    def only(xs):
        a,=xs
        return a


    def extract(pattern,s):
        return only(re.findall(pattern,s))


    def check(a):
        name=a["name"]
        opts=a["options"]
        h="\n".join(a.get("history",[]))or a.get("recap","")
        assert sum(h.count(v)for v in MIDDLES[name])==1
        assert len(opts)==len(set(opts.values()))==3
        return "".join(DISPATCH[name](x,h,opts)for x in a["opening"])


    @lru_cache(None)
    def pack(lower,upper,pair,raised):
        # Independent geometric check of actual 3D centers, including the box faces.
        def point(c,z):
            j,i=divmod(ord(c)-65,5)
            return 4+i*4,4+j*4,z+int(raised)
        def apart(a,b):
            return sum((u-v)**2 for u,v in zip(a,b))>=64
        def legal(pts):
            return all(apart(a,b)for a,b in combinations(pts,2))
        outer=[point(c,4)for c in lower]+[point(c,18)for c in upper]
        sites={chr(i):point(chr(i),11)for i in range(65,90)}
        assert all(all(4<=u<=v-4 for u,v in zip(p,(24,24,22+int(raised))))for p in outer+list(sites.values()))
        assert legal(outer+[sites[c]for c in pair])
        def count(block):
            fixed=block+[sites[c]for c in pair]
            pool={c:p for c,p in sites.items()if all(apart(p,q)for q in fixed)}
            return sum(legal(ps)for ps in combinations(pool.values(),4))
        assert count(outer[:6])>=2 and count(outer[6:])>=2
        return count(outer)


    def sockets(x,h,opts):
        low=extract(r"lower layer occupies ([A-Y]{6})\.",x)
        up=extract(r"upper layer occupies ([A-Y]{6})\.",h)
        assert "ABCDE\nFGHIJ\nKLMNO\nPQRST\nUVWXY" in h
        assert len(set(low+up))==9
        return only(k for k,v in opts.items()if pack(low,up,extract(r"Reserve sockets ([A-Y]{2})\.",v),"all three layers upward" in h))


    def ranks():
        # The stationary side of a fold stays down. Capsizing a moving stack reverses order.
        sheet={(x,y):[(x,y)]for x,y in product(range(4),repeat=2)}
        for axis,line,high in [(1,2,True),(0,2,False),(1,1,True),(0,3,False)]:
            nxt={}
            for p,stack in sheet.items():
                if (p[axis]>=line)==high:
                    target=list(p)
                    target[axis]=2*line-1-p[axis]
                    key=tuple(target)
                    nxt[key]=stack[::-1]+sheet[key]
            sheet=nxt
        return {p:i for i,p in enumerate(only(sheet.values()),1)}


    @lru_cache(None)
    def cuts(inventory,alt):
        # Count exposed intervals by scanning original cell edges. Pairs of coincident
        # straight intervals cancel except for the two overhangs at their ends.
        rank=ranks()
        lengths=(Q(1,8),Q(3,10)if alt else Q(1,4))
        def count(depths):
            interior=36
            exterior=44
            for vertical in (False,True):
                for line in range(1,4):
                    for segment in range(4):
                        def point(x,y):
                            return (x,y)if vertical else (y,x)
                        p,q=point(line-1,segment),point(line,segment)
                        for endpoint in (segment,segment+1):
                            x,y=point(line,endpoint)
                            h=depths[(x%2)+2*(y%2)]
                            if lengths[rank[p]<=h]!=lengths[rank[q]<=h]:
                                if endpoint in (0,4):
                                    exterior+=1
                                else:
                                    interior+=1
            return interior,exterior
        return [count(p)for p in permutations(inventory)]


    def creases(x,h,opts):
        hole=int(extract(r"holes together have (\d+) edges",x))
        outside=int(extract(r"outside contour has (\d+) edges",h))
        out=[]
        for label,v in opts.items():
            inv=tuple(map(int,extract(r"Use depths ([0-9,]+)\.",v).split(",")))
            assert sum(inv)==14 and len(set(inv))==4
            pairs=cuts(inv,"3/10" in h)
            assert sum(i==hole for i,j in pairs)>=2
            assert sum(j==outside for i,j in pairs)>=2
            if (hole,outside)in pairs:
                out.append(label)
        return only(out)


    @lru_cache(None)
    def split_table(first,correction,neg):
        fixed="a ac bce ae be bd cd bc".split()
        def fn(bits):
            x=dict(zip("abcde",bits))
            def gate(w):
                a,b,c,d=[x[i]for i in w]
                return (b and d)or(not a and not b and c!=d)
            val=gate(first)^gate("eacd")^neg
            for m in [*fixed,*correction]:
                val^=all(x[j]for j in m)
            return int(val)
        table={b:fn(b)for b in product((0,1),repeat=5)}
        # Truth-table recursion. Test affine leaves by fitting the constant and the
        # five linear terms on the remaining subcube, then checking every entry.
        @lru_cache(None)
        def solve(mask,d):
            free=[i for i,k in enumerate(mask)if k==-1]
            base=tuple(max(0,k)for k in mask)
            c=table[base]
            coeff={i:c^table[base[:i]+(1,)+base[i+1:]] for i in free}
            if all(table[b]==(c+sum(b[i]*coeff[i]for i in free))%2 for b in table
                   if all(k==-1 or k==b[i]for i,k in enumerate(mask))):
                return frozenset([-1])
            if not d:
                return frozenset()
            return frozenset(i for i in free if all(solve(mask[:i]+(t,)+mask[i+1:],d-1)for t in (0,1)))
        empty=(-1,)*5
        assert not solve(empty,2)
        return [(solve(empty[:i]+(0,)+empty[i+1:],2),solve(empty[:i]+(1,)+empty[i+1:],2))for i in range(5)]


    def affine(x,h,opts):
        first=extract(r"first copy is ([a-e]{4})\.",x)
        correction=tuple(extract(r"correction polynomial is ([a-e+ ]+)\.",h).split(" + "))
        assert "eacd" in h and "a+ac+bce+ae+be+bd+cd+bc" in h
        table=split_table(first,correction,"Negate the output" in h)
        wins=[]
        for label,v in opts.items():
            i="abcde".index(extract(r"Split first on ([a-e])\.",v))
            a,b=table[i]
            assert (a or b)and not a&b and -1 not in a|b
            if a and b:wins.append(label)
        return only(wins)


    def mm(U,V):
        return tuple(sum(U[2*i+k]*V[2*k+j]for k in (0,1))for i,j in product((0,1),repeat=2))


    def plus(U,V):
        return tuple(a+b for a,b in zip(U,V))


    I=(1,0,0,1)
    A=(2,-1,0,-1)
    B=(-1,0,-2,2)
    assert all(mm(M,M)==plus(M,plus(I,I))for M in [A,B])
    assert mm(mm(A,B),A)==mm(mm(B,A),B)


    @lru_cache(None)
    def cyclic(w):
        assert Counter(w)==Counter("ABab"*3)
        # Work in H3 using its six permutation labels as a spanning family.
        # A right multiplication reducing the inversion number applies s^2=s+2.
        ex={(1,2,3):Q(1)}
        perm=(1,2,3)
        prod=I
        for letter in w:
            j=int(letter.upper()=="B")
            def step(p):
                a=list(p)
                a[j],a[j+1]=a[j+1],a[j]
                return tuple(a)
            perm=step(perm)
            M=(A,B)[j]
            if letter.islower():
                M=tuple(Q(m-i,2)for m,i in zip(M,I))
            prod=mm(prod,M)
            nxt=defaultdict(Q)
            for p,v in ex.items():
                h=v/2 if letter.islower()else v
                if p[j]>p[j+1]:
                    nxt[p]+=h
                    nxt[step(p)]+=2*h
                else:
                    nxt[step(p)]+=h
                if letter.islower():nxt[p]-=h
            ex=nxt
        assert perm==(1,2,3)
        longest=ex[3,2,1]
        sig=(ex[1,2,3],ex[2,1,3]+ex[1,3,2]+2*longest,ex[2,3,1]+ex[3,1,2]+longest)
        assert 2*sig[0]+sig[1]-2*sig[2]==prod[0]+prod[3]
        return sig,prod[0]+prod[3]


    def braid(x,h,opts):
        u=extract(r"first block is ([ABab]{6})\.",x)
        v=extract(r"second block is ([ABab]{6})\.",h)
        stride=-1 if "Reverse the sequence" in h else 1
        sig,t=cyclic((u+v)[::stride])
        wins=[]
        for label,s in opts.items():
            other,witness=cyclic(extract(r"Use the word ([ABab]{12})\.",s)[::stride])
            if sig==other:
                wins.append(label)
            else:
                assert t!=witness
        return only(wins)


    DISPATCH=dict(socketlayers=sockets,creasesteps=creases,affineleaves=affine,cyclicbraids=braid)
    return check(spec)


def r55_hled(spec):
    """Offline certificates with independent requirement-deletion checks."""
    from fractions import Fraction as Q
    from functools import lru_cache
    from itertools import product, combinations
    import re

    MIDDLES={
        "busyinterval":("The second pooled report concerns types 1 and 3.",
                        "The second pooled report concerns types 5 and 6."),
        "heatcomposition":("The second test uses (2,−1,1) and (2,1,−1).",
                           "The second test uses (1,−1,2) and (1,1,−2)."),
        "pairedchains":("The second context reverses bit 1.","The second context reverses bit 4.")
    }
    MIDDLE=MIDDLES
    REQUIREMENTS={
        "busyinterval":("mean","slow share"),
        "heatcomposition":("line law","commutation"),
        "pairedchains":("connected","degree")
    }


    def only(v):
        x,=v
        return x


    def history(a):
        h="\n".join(a.get("history",[]))or a.get("recap","")
        assert sum(h.count(v)for v in MIDDLES[a["name"]])==1
        return h


    def test(a):
        name=a["name"]
        opts=a["options"]
        assert len(opts)==len(set(opts.values()))==3
        h=history(a)
        return [{k:DISPATCH[name](x,h,v)for k,v in opts.items()}for x in a["opening"]]


    def check(a):
        ans=[]
        for row in test(a):
            key=only(k for k,v in row.items()if v["both"])
            for k,v in row.items():
                if k==key:
                    assert all(v["each"])
                elif a["name"]=="pairedchains":
                    assert all(v["each"])  # separate witnesses, no common one
                else:
                    assert sum(v["each"])==1  # each rival proves one part universally
            ans.append(key)
        return "".join(ans)


    def deletions(a):
        # For each option, list the requirements whose deletion would make it valid.
        labels=REQUIREMENTS[a["name"]]
        return [{k:[labels[i]for i in range(2)if v["each"][1-i]]for k,v in row.items()}for row in test(a)]


    def rref(rows,n):
        mat=[list(map(Q,row))for row in rows]
        piv=[]
        for j in range(n):
            i=len(piv)
            z=next((s for s in range(i,len(mat))if mat[s][j]),None)
            if z is None:continue
            mat[i],mat[z]=mat[z],mat[i]
            mat[i]=[x/mat[i][j] for x in mat[i]]
            for k in range(len(mat)):
                if k!=i and mat[k][j]:
                    mat[k]=[x-mat[k][j]*y for x,y in zip(mat[k],mat[i])]
            piv.append(j)
        return mat,piv


    def pool(p):
        return tuple(map(int,only(re.findall(r"types (\d) and (\d)\.",p))))


    @lru_cache(None)
    def fresh_law(pairs,elapsed):
        # The proof uses encounter frequencies q. Independently solve directly in
        # fresh frequencies p by multiplying through by the positive mean length.
        m=(2,3,4,6,7,8)
        I=range(6)
        target=5 if elapsed else 10
        factor=1 if elapsed else 2
        rows=[[1]*6+[1],[t*(factor*t-target)for t in m]+[0]]
        for pair in pairs:
            rows.append([m[i]*(3*int(i+1 in pair)-1)for i in I]+[0])
        mat,piv=rref(rows,6)
        assert len(piv)==5
        j=only(set(I)-set(piv))
        p0=[Q(0)]*6
        direction=[Q(0)]*6
        direction[j]=1
        for i,c in enumerate(piv):
            p0[c]=mat[i][-1]
            direction[c]=-mat[i][j]
        lo=max(-p0[i]/direction[i]for i in I if direction[i]>0)
        hi=min(-p0[i]/direction[i]for i in I if direction[i]<0)
        assert lo<hi
        points=[]
        bounds=[]
        for t in (lo,hi):
            p=tuple(p0[i]+direction[i]*t for i in I)
            assert sum(p)==1 and min(p)>=0
            mean=sum(x*u for x,u in zip(m,p))
            q=[x*u/mean for x,u in zip(m,p)]
            assert sum(factor*x*u for x,u in zip(m,q))==target
            assert all(sum(q[i-1]for i in pair)==Q(1,3)for pair in pairs)
            points.append(p)
            bounds.append((mean,sum(p[3:])))
        tops=tuple(map(max,zip(*bounds)))
        each=(tops[0]<=Q(22,5),tops[1]<=Q(1,3))
        return dict(each=each,both=all(each),maxima=tops,endpoints=points)


    def queue(x,h,v):
        pairs=pool(x),pool(only(s for s in h.split(".")if "second pooled report concerns" in s)+"."),pool(v)
        assert "2,3,4,6,7,8" in h and "22/5" in h
        return fresh_law(pairs,"mean elapsed duration" in h)


    def pair(s):
        return tuple(tuple(map(int,u.replace("−","-").split(",")))for u in re.findall(r"\(([−\d,]+)\)",s))


    @lru_cache(None)
    def classify(pairs):
        # Work in all six free entries of H directly, without relying on the
        # determinant tables. Every supplied test imposes both ordered conditions.
        I=range(3)
        pos=[(i,j)for i,j in product(I,repeat=2)if i!=j]
        rows=[]
        for x,y in pairs:
            assert len(x)==len(y)==3
            for a,b in [(x,y),(y,x)]:
                rows.append([a[i]*b[j]for i,j in pos])
        assert len(rref(rows[:4],6)[1])==4
        mat,piv=rref(rows,6)
        sols=[]
        for j in set(range(6))-set(piv):
            v=[Q(0)]*6
            v[j]=1
            for i,c in enumerate(piv):
                v[c]=-mat[i][j]
            assert all(sum(x*y for x,y in zip(row,v))==0 for row in rows)
            H=[[Q(0)for i in I]for j in I]
            for (r,c),a in zip(pos,v):H[r][c]=a
            sols.append(H)
        # Probe e_i+e_j for the line law and e_i,e_j for commutation.
        assert len(sols)<=1
        line=all(H[i][j]+H[j][i]==0 for H in sols for i,j in pos)
        commute=all(H[i][j]==H[j][i]for H in sols for i,j in pos)
        assert (line and commute)==(not sols)
        return dict(each=(line,commute),both=line and commute,defect=sols)


    def heat(x,h,v):
        second=only(re.findall(r"second test uses [^.]+\.",h))
        assert "2bg+Hg" in h and "diagonal" in h
        return classify((pair(x),pair(second),pair(v)))


    NODES="123456789J"


    def graph_conditions(word,table,extra):
        edges=["12","34","56","78","9J"]
        edges.extend(row[bit]for row,bit in zip(table,word))
        assert len(set(edges))==len(edges)==9
        # Compute mixed differences of the log mass. Unlisted interventions and
        # all single-site terms cancel, so the mixed difference is independent of
        # the values of the other eight spins.
        def energy(negative):
            values={x:1-2*int(x in negative)for x in NODES}
            unary=sum(i*values[x]for i,x in enumerate(NODES[:9],1))-2*values["J"]
            return sum(values[x]*values[y]for x,y in edges)+int(extra)*unary
        adj={x:set()for x in NODES}
        for u,v in combinations(NODES,2):
            odds=energy("")+energy(u+v)-energy(u)-energy(v)
            assert odds in (0,4)
            if odds:
                adj[u].add(v)
                adj[v].add(u)
        found={"1"}
        for _ in NODES:
            found.update(set().union(*(adj[i]for i in found)))
        return len(found)==10,max(map(len,adj.values()))<=2


    @lru_cache(None)
    def graph_table(tables,extra):
        return [{w:graph_conditions(w,t,extra)for w in product(range(2),repeat=4)}for t in tables]


    def chains(x,h,v):
        lines=re.findall(r"[12-9J]{2}/[12-9J]{2}",h)
        assert len(lines)==8
        rows=tuple(tuple(z.split("/"))for z in lines)
        first,second=graph_table((rows[:4],rows[4:]),"normalization by" in h)
        a=int(only(re.findall(r"reverses bit (\d)",x)))-1
        b=int(only(re.findall(r"reverses bit (\d)",h)))-1
        u,t=[int(i)-1 for i in re.findall(r"\d",v)]
        each=[[],[]]
        both=[]
        sep=[0,0]
        for word in product(range(2),repeat=4):
            w,z=list(word),list(word)
            w[a]^=1
            for j in [b,u,t]:z[j]^=1
            z[1]^=z[3]
            p=first[tuple(w)]
            q=second[tuple(z)]
            sep[0]+=all(p)
            sep[1]+=all(q)
            for j in range(2):
                if p[j]and q[j]:each[j].append(word)
            if all(p)and all(q):both.append(word)
        assert sep==[3,3] and len(both)<=1
        return dict(each=tuple(map(bool,each)),both=bool(both),words=each,joint=both)


    DISPATCH=dict(busyinterval=queue,heatcomposition=heat,pairedchains=chains)
    return check(spec)


def r55_hlee(spec):
    """Replay the six cards and their unissued factor settings without labels or source files."""
    from bisect import bisect_left
    from fractions import Fraction as Q
    from functools import lru_cache
    from itertools import combinations, permutations, product
    from math import gcd
    import re

    MIDDLES = {
        "tailbridges": ("The column record starts at offset 9.", "The column record starts at offset 11."),
        "sightlineposts": ("The first packet goes to zone L.", "The first packet goes to zone R."),
        "roundingcells": ("The calibration multiplier g is 1.0.", "The calibration multiplier g is 1.1.")
    }

    THIRD = {
        "tailbridges": "The row record starts at offset 5.",
        "sightlineposts": "The ordered packet pair is M then N.",
        "roundingcells": "The raw interval for r is [9.9,11]."
    }


    def one(xs):
        v, = xs
        return v


    def tailbridges(h,opening,options):
        u=int(one(re.findall(r"row record starts at offset (\d+)\.",opening)))
        v=int(one(re.findall(r"column record starts at offset (\d+)\.",h)))
        row,col=one(re.findall(r"row word is (\d+) and the column word is (\d+)\.",h))
        order=one(re.findall(r"\b(?:[1-4]{2} ){15}[1-4]{2}\b",h)).split()
        assert len(set(order))==16 and (len(row),len(col))==(12,18)
        step=gcd(len(row),len(col))
        seq=[row[(j+u)%len(row)]+col[(j+v)%len(col)] for j in range(len(row)*len(col)//step)]
        # Recurrence checked both by following copies and by matching residue classes.
        assert set(seq)=={a+b for i,a in enumerate(row)for j,b in enumerate(col)if (j-v-i+u)%step==0}
        assert len(seq)==36 and len(set(seq))==13
        evidence={}
        for key,prop in options.items():
            missing=re.fullmatch(r"Omit sections (\d\d), (\d\d), (\d\d)\.",prop).groups()
            cuts=[0]+sorted(order.index(w)+1 for w in missing)+[17]
            assert sorted(b-a for a,b in zip(cuts,cuts[1:]))==[2,3,4,8]
            assert all(sorted(w[d] for w in missing)==list("124")for d in (0,1))
            assert not (set(seq[:3]) & set(missing))
            first=next(((j,w)for j,w in enumerate(seq)if w in missing),None)
            assert (first is None)==(set(missing)==set(order)-set(seq))
            # Every noncompulsory direct edge admits a bypass in every phase.
            if not first:
                for a,b in missing:
                    assert all(a!=s[0] or b!=s[1] for s in seq)
            evidence[key]=first
        return one(k for k,conflict in evidence.items()if conflict is None),evidence


    def det(a,b,c):
        return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])


    def distinct(x,y):
        return x[0]!=y[0] and x[1]!=y[1]


    @lru_cache(None)
    def sites(coords):
        trees={k:(int(x),int(y))for k,x,y in coords}
        assert len(trees)==8 and all(det(*t)for t in combinations(trees.values(),3))
        E,F=trees.pop("E"),trees.pop("F")
        assert E==(0,0) and F==(36,0)
        points={}
        for a,b in permutations(trees,2):
            x,y=trees[a],trees[b]
            d=det(E,x,(y[0]-36,y[1]))
            if not d:
                continue
            t,s=Q(36*y[1],d),Q(36*x[1],d)
            if min(t,s)<=1:
                continue
            z=t*x[0],t*x[1]
            assert z==(36+s*(y[0]-36),s*y[1])
            assert all(det(z,g,h) for g,h in combinations(trees.values(),2))
            points[a+b]=z
        assert len(points)==len(set(points.values()))==12
        return points


    def sightlineposts(h,opening,options):
        first,second=one(re.findall(r"packet pair is ([KMNT]) then ([KMNT])\.",opening))
        zone=one(re.findall(r"first packet goes to zone ([LR])\.",h))
        pts=sites(tuple(re.findall(r"([A-H])=\((\d+),(\d+)\)",h)))
        pairs={k:((p,q),(r,s))for k,p,q,r,s in re.findall(
            r"([KMNT]) \[([A-H]{2}) ([A-H]{2})\] \[([A-H]{2}) ([A-H]{2})\]",h)}
        assert len(pairs)==4
        assert all(len(set(t+u))==4 and set(t+u)<=set(pts)for t,u in pairs.values())
        assert "y<12" in h and r"x\ge26" in h
        threshold=28 if r"x\ge28" in h else 26
        assert all(x<26 or x>=28 for x,y in pts.values())
        zones={"L":{k for k,(x,y)in pts.items()if y<12},
               "R":{k for k,(x,y)in pts.items()if x>=threshold}}
        assert set(pts)==zones["L"]|zones["R"]
        evidence={}
        for key,prop in options.items():
            start=one(re.findall(r"Start at post ([A-H]{2})\.",prop))
            assert start in pts
            branches={}
            for area,available in zones.items():
                pack=first if area==zone else second
                responses={q:tuple(tuple(z for z in ticket if distinct(start,z) and distinct(q,z))
                                  for ticket in pairs[pack])
                           for q in sorted(available)if distinct(q,start)}
                assert len(responses)>=2
                # Seeing either last ticket before selecting q would rescue every start.
                assert all(any(w[i]for w in responses.values())for i in (0,1))
                # A losing q comes with the index of an adversarial ticket. A winning
                # one gives actual third posts for each ticket, in the printed order.
                wins={q:tuple(t[0]for t in w)for q,w in responses.items()if all(w)}
                traps={q:next(i for i,z in enumerate(w)if not z)for q,w in responses.items()if not all(w)}
                branches[area]=dict(packet=pack,wins=wins,traps=traps)
            assert any(d["wins"]for d in branches.values())
            assert not (set(branches["L"]["wins"])&set(branches["R"]["wins"]))
            evidence[key]=branches
        assert all(sum(bool(b[area]["wins"])for b in evidence.values())==2 for area in zones)
        return one(k for k,d in evidence.items()if all(t["wins"]for t in d.values())),evidence


    @lru_cache(None)
    def grid():
        # Only arguments in [1,22] occur, so more distant decades cannot win.
        ranks={}
        for a,b,e in product(range(1,16),range(1,16),range(-1,3)):
            x=Q(a,b)*10**e if e>=0 else Q(a,b*10)
            ranks[x]=min(ranks.get(x,(16,16,16)),(b,a,abs(e)))
        assert 1 in ranks and 22 in ranks
        return tuple(sorted(ranks)),ranks


    @lru_cache(None)
    def reduce_q(x,prefer_upper=False):
        nums,ranks=grid()
        assert 1<=x<=22
        i=bisect_left(nums,x)
        return min(nums[i-1:i+1],key=lambda z:(abs(x-z),-z if prefer_upper else ranks[z]))


    @lru_cache(None)
    def program(prop,z):
        import ast
        form=one(re.findall(r"Use ([z0-9()+*/]+)\.",prop))
        def run(node,exact):
            if isinstance(node,ast.Name) and node.id=="z":
                return z
            if isinstance(node,ast.Constant)and isinstance(node.value,int)and 1<=node.value<=15:
                return Q(node.value)
            assert isinstance(node,ast.BinOp)
            a,b=run(node.left,exact),run(node.right,exact)
            if isinstance(node.op,ast.Mult):
                value=a*b
            elif isinstance(node.op,ast.Div):
                value=a/b
            else:
                assert isinstance(node.op,ast.Add)
                value=a+b
            return value if exact else reduce_q(value)
        expr=ast.parse(form,mode="eval").body
        assert run(expr,True)==(z+9)/6
        return run(expr,False)


    def accepts(x,y):
        return 193**2*x<=200**2*y**2<=207**2*x


    @lru_cache(None)
    def audit(low,high,upper,prop):
        nums,ranks=grid()
        lo,hi=reduce_q(low),reduce_q(high)
        def result(x):
            return program(prop,reduce_q(x,upper))
        probes={low,(low+high)/2,high}
        probes.update(z for z in nums if low<=z<=high and (high<=11 or ranks[z][0]<=6))
        assert all(accepts(x,result(x)) for x in probes)
        assert 1<lo<=hi<22
        # Partition by every sensor tie, testing actual boundary values and the
        # one-sided limits on the adjacent open cells independently.
        breaks=[low]+[(a+b)/2 for a,b in zip(nums,nums[1:])if 2*low<a+b<2*high]+[high]
        bad=[x for x in breaks if not accepts(x,result(x))]
        merged=[]
        unsafe=False
        for a,b in zip(breaks,breaks[1:]):
            x=(a+b)/2
            z=reduce_q(x,upper)
            y=program(prop,z)
            if merged and merged[-1][-1]==y:
                merged[-1]=(merged[-1][0],b,y)
            else:
                merged.append((a,b,y))
            for end in (a,b):
                if not accepts(end,y):
                    unsafe=True
                    # Recover a strict interior witness even when the tie selects
                    # the other adjacent output. The violation threshold is rational.
                    t=(200*y/(207 if 200**2*y**2>207**2*end else 193))**2
                    w=(end+min(b,max(a,t)))/2
                    assert a<w<b and reduce_q(w,upper)==z and not accepts(w,y)
                    bad.append(w)
        examples=tuple(map(Q,("8.8","9.666","9.7","10.3","10.36","11.35","11.75")))
        witness=next((x for x in examples if low<x<high and not accepts(x,result(x))),None)
        assert bool(bad)==unsafe==(witness is not None)
        if bad:
            assert witness not in breaks and witness not in probes
            return False,(witness,reduce_q(witness,upper),result(witness))
        assert len(merged)==2
        return True,tuple(merged)


    def roundingcells(h,opening,options):
        low,high=map(Q,one(re.findall(r"raw interval for r is \[([\d.]+),([\d.]+)\]\.",opening)))
        g=Q(one(re.findall(r"calibration multiplier g is (\d+(?:\.\d+)?)\.",h)))
        assert "7/200" in h
        upper="choosing the larger value" in h
        evidence={k:audit(g*low,g*high,upper,p)for k,p in options.items()}
        return one(k for k,v in evidence.items()if v[0]),evidence


    def replay(a):
        h="\n\n".join(a["history"])
        name=a["name"]
        solve={"tailbridges":tailbridges,"sightlineposts":sightlineposts,"roundingcells":roundingcells}[name]
        assert sum(h.count(s)for s in MIDDLES[name])==1
        return [solve(h,opening,a["options"])for opening in a["opening"]]


    def check(a):
        return "".join(winner for winner,_ in replay(a))
    return check(spec)


def r55_leana(spec):
    def check(a):
        from itertools import product,permutations,combinations
        from fractions import Fraction as F
        import re
        history='\n'.join(a.get('history',[])) or a.get('recap','')
        choices=a['options']
        if a['name']=='signtubes':
            marker='T=−1−(u+3)(u+1)(u−3)/8'
            altered='T=−1−(−u+3)(−u+1)(−u−3)/8'
            alt=altered in history
            if history:assert (marker in history)!=alt and all(t in history for t in [
                'p=X¹⁰⁰−2','u=2X²−23','P=(u+1)(u−1)(u−3h)','A=(X+1)(13u−u³)/12',
                'B=(X+1)(u³−7u)/6','C=(X+1)(u²−5)/4, D=X−1',
                'M₁=X(X+1)T','(F(X,iP)−(iP)⁵)²=(p P Mᵢ)²'])
            # Dense coefficient arithmetic over Q; recompute actual restrictions.
            class Poly(tuple):
                def __new__(cls,v):
                    z=list(v)
                    while z and not z[-1]:z.pop()
                    return tuple.__new__(cls,z)
                def __add__(p,q):
                    return Poly((p[i]if i<len(p)else 0)+(q[i]if i<len(q)else 0) for i in range(max(len(p),len(q))))
                def __rmul__(p,r):return Poly(r*c for c in p)
                def __sub__(p,q):return p+(-1)*q
                def __mul__(p,q):
                    z=[0]*(len(p)+len(q))
                    for i,b in enumerate(p):
                        if b:
                            for j,c in enumerate(q):
                                if c:z[i+j]+=b*c
                    return Poly(z)
                def __divmod__(p,q):
                    rem=list(p);out=[0]*max(0,len(p)-len(q)+1)
                    for i in reversed(range(len(out))):
                        b=F(rem[i+len(q)-1],q[-1])
                        out[i]=b
                        for j,c in enumerate(q):rem[i+j]-=b*c
                    return Poly(out),Poly(rem)
            one=Poly([1]);X=Poly([0,1]);u=2*(X*X)-23*one;u2=u*u;u3=u2*u
            fs={'A':F(1,12)*((X+one)*(13*u-u3)),'B':F(1,6)*((X+one)*(u3-7*u)),
                'C':F(1,4)*((X+one)*(u2-5*one)),'D':X-one}
            def sides(s):
                names=re.search(r'=\(([A-D]{2}),([A-D]{2})\)',s).groups()
                assert sorted(''.join(names))==list('ABCD')
                return tuple(fs[i]*fs[j]for i,j in names)
            def solve(line):
                h=int(re.search(r'h=(−?1)',line)[1].replace('−','-'))
                factors=[u+one,u-one,u-3*h*one]
                P=factors[0]*factors[1]*factors[2]
                winners=[]
                for t in (u,(-1)*u):
                    T=(-1)*one-F(1,8)*((t+3*one)*(t+one)*(t-3*one))
                    m=X*(X+one)*T
                    wins=[]
                    for key,s in choices.items():
                        b,c=sides(s);values=[b,m,c]
                        for i,j in combinations(range(3),2):
                            # The line J+K Y realizes i,j. The sign at j is free.
                            for f in (1,-1):
                                K=F(1,j-i)*(f*values[j]-values[i])
                                J=P*(values[i]-i*K)
                                if J and len(J)<=100:
                                    assert J+i*(P*K)==P*values[i] and J+j*(P*K)==f*(P*values[j])
                                    break
                            else:raise AssertionError('pair fails')
                        local=[set()for _ in factors];good=[]
                        for e,f in product((1,-1),repeat=2):
                            N=[e*b,m,f*c];delta=N[0]-2*m+N[2]
                            for r,q in enumerate(factors):
                                if not divmod(delta,q)[1]:local[r].add((e,f))
                            coef,rem=divmod(delta,P)
                            if not rem:
                                J=P*N[0];K=m-N[0];L=F(1,2)*coef
                                assert J and len(J)<=100
                                for i,n in enumerate(N):
                                    y=i*P
                                    assert J+K*y+L*y*(y-P)==P*n
                                good.append((e,f))
                        assert all(len(g)==1 for g in local)
                        assert set.intersection(*local)==set(good)
                        if good:wins.append(key)
                    assert len(wins)==1
                    winners.append(wins[0])
                assert winners[0]!=winners[1]
                return winners[int(alt)]
        elif a['name']=='chainlabels':
            marker='x=(2,7,18,3) and y=(16,11,24,h)'
            altered='x=(2,18,7,3) and y=(16,24,11,h)'
            alt=altered in history
            if history:assert (marker in history)!=alt and all(t in history for t in [
                'q(s)=s₁s₂s₃s₄',
                'q(s)(x·s), q(s)(y·s)','A_s=I+E(o,a_s)','B_s=I+E(a_s,b_s)','C_s=I+R(b_s,v_s)'])
            signs=list(product((-1,1),repeat=4))
            def dot(u,v):return sum(a*b for a,b in zip(u,v))
            def q(s):return s[0]*s[1]*s[2]*s[3]
            def low(s):return (1,*s,*(a*b for a,b in combinations(s,2)))
            phi=list(zip(*(low(s)+tuple(q(s)*a for a in (*s,1))for s in signs)))
            assert len(phi)==16 and all(dot(a,b)==16*(i==j)for i,a in enumerate(phi)for j,b in enumerate(phi))
            # Any dependence is q times an affine function. Along a direction
            # with nonzero slope each of the eight pairs contains a nonzero value.
            for i in range(4):
                pairs={(s[:i]+s[i+1:])for s in signs}
                assert len(pairs)==8 and all({p[:i]+(t,)+p[i:]for t in (1,-1)}<=set(signs)for p in pairs)
            def mul(A,B):
                # Store only the strictly upper entries of I+A and I+B.
                C=A.copy()
                for ij,v in B.items():C[ij]=C.get(ij,0)+v
                for (i,j),v in A.items():
                    for (k,l),w in B.items():
                        if j==k:C[i,l]=C.get((i,l),0)+v*w
                return {ij:v for ij,v in C.items()if v}
            def comm(A,B):
                assert not mul(A,{ij:-v for ij,v in A.items()}) and not mul(B,{ij:-v for ij,v in B.items()})
                return mul(mul(mul(A,B),{ij:-v for ij,v in A.items()}),{ij:-v for ij,v in B.items()})
            def moves(text):
                i,j,k,l=[int(r)-1 for r in re.findall(r'\d+',text)]
                assert sorted([i,j,k,l])==list(range(4))
                return {i:j,j:i,k:l,l:k}
            def solve(line):
                h=int(re.search(r'h=(\d+)',line)[1]);wins=[]
                for idx in [(0,1,2,3),(0,2,1,3)]:
                    x=tuple((2,7,18,3)[i]for i in idx)
                    y=tuple((16,11,24,h)[i]for i in idx)
                    rows={s:low(s)+(q(s)*dot(x,s),q(s)*dot(y,s))for s in signs}
                    for j,v in enumerate(rows.values()):
                        A={(0,j+1):1};B={(j+1,j+17):1};C={(j+17,33+r):t for r,t in enumerate(v)if t}
                        assert comm(comm(A,B),C)=={(0,33+r):t for r,t in enumerate(v)if t}
                    # First eleven coordinate functions are independent. Last two
                    # lie in the orthogonal cubic span and have independent coefficients.
                    det=x[0]*y[1]-x[1]*y[0]
                    assert det
                    kernel=[[q(s)for s in signs]]
                    for i in [2,3]:
                        n=[x[1]*y[i]-y[1]*x[i],y[0]*x[i]-x[0]*y[i],0,0]
                        n[i]=det
                        assert dot(x,n)==dot(y,n)==0
                        kernel.append([q(s)*dot(n,s)for s in signs])
                    witness=tuple((-1,8,-3,0)[i]for i in idx)
                    rel=[q(s)*dot(witness,s)for s in signs]
                    def result(r,order):
                        return tuple(dot(r,col)for col in zip(*(rows[s]for s in order)))
                    assert all(not any(result(r,signs))for r in kernel+[rel])
                    ok=[]
                    for key,text in choices.items():
                        p=moves(text)
                        order=[tuple(s[p[i]]for i in range(4))for s in signs]
                        assert set(order)==set(signs)
                        valid=all(not any(result(r,order))for r in kernel)
                        assert valid==(not any(result(rel,order)))
                        if valid:ok.append(key)
                    assert len(ok)==1
                    wins.append(ok[0])
                assert wins[0]!=wins[1]
                return wins[int(alt)]
        else:raise KeyError(a['name'])
        return ''.join(solve(line)for line in a['opening'])
    return check(spec)


def r55_leanb(spec):
    def check(a):
        from itertools import product,permutations,combinations
        from fractions import Fraction as F
        import re
        history='\n'.join(a.get('history',[])) or a.get('recap','')
        choices=a['options']
        if a['name']=='anglesupport':
            from functools import lru_cache
            old='The signs satisfy σ_A=−h and σ_B=h.'
            alt='The signs satisfy σ_A=h and σ_B=−h.' in history
            if history:assert (old in history)!=alt and all(t in history for t in [
                '(−5,0), (5,0), (−3,3), (−1,−1), (−2,3)','(X−C)·(D−C)',
                'at most three tests on each path','12 and 15','12,23,25','12,23,34'])
            sites=[(-5,0),(5,0),(-3,3),(-1,-1),(-2,3)]
            assert all(x*x+y*y<25 for x,y in sites[2:])
            def negative(i,j,k):
                u,v=sites[i];x,y=sites[j];z,w=sites[k]
                t=(u-x)*(u-z)+(v-y)*(v-w)
                assert t
                return t<0
            for i,row in enumerate([[],[],[12,15],[12,23,25],[12,23,34]]):
                assert [10*(j+1)+k+1 for j,k in combinations(range(5),2)if i not in(j,k)and negative(i,j,k)]==row
            alphabet='ABCDE'
            states=[dict(zip(alphabet,p))for p in permutations(range(5))]
            ids=frozenset(range(len(states)))
            answer=[frozenset(k for k in alphabet if s[k]<2)for s in states]
            masks={i+j+k:frozenset(t for t,w in enumerate(states)if negative(w[i],w[j],w[k]))
                   for i in alphabet for j,k in combinations(alphabet,2)if i not in(j,k)}
            def fork(U,q):return [U&masks[q],U-masks[q]]
            @lru_cache(None)
            def outputs(U):return len({answer[i]for i in U})
            @lru_cache(None)
            def possible(U,d):
                if outputs(U)<=1:return True
                if outputs(U)>2**d:return False
                return any(all(possible(v,d-1)for v in fork(U,q))for q in masks if 0<len(U&masks[q])<len(U))
            def second(U):
                return {q for q in masks if 0<len(U&masks[q])<len(U)and all(possible(v,1)for v in fork(U,q))}
            def solve(line):
                h=int(re.search(r'h=(−?1)',line)[1].replace('−','-'))
                wins=[]
                for flag in (h,-h):
                    S=(masks['CAD']-masks['CBD'])if flag==1 else(masks['CBD']-masks['CAD'])
                    assert len(S)==20 and outputs(S)==5
                    ok=[]
                    for key,s in choices.items():
                        q=''.join(re.search(r'T\(([A-E]);([A-E]),([A-E])\)',s).groups())
                        L,R=fork(S,q)
                        assert [outputs(L),outputs(R)]==[3,4]
                        l,r=second(L),second(R)
                        assert l and bool(l)==possible(L,2) and bool(r)==possible(R,2)
                        # Each larger branch splits again with at most three possible
                        # pairs per child. Only a two-two split could close it in time.
                        assert min(max(outputs(T)for T in fork(R,w))for w in masks)<=3
                        if r:
                            assert len(r)==1 and not l&r
                            ok.append(key)
                    assert len(ok)==1
                    wins.append(ok[0])
                assert wins[0]!=wins[1]
                return wins[int(alt)]
        elif a['name']=='peakbridges':
            marker='The right comparison starts at S=27+h.'
            alt='The right comparison starts at S=39−h.' in history
            if history:assert (marker in history)!=alt and all(t in history for t in [
                'from 1 through 64','300 and 300+2d','b_d(i)=a_d(180+i) for 0≤i≤55',
                'i=0 and require |b₉(i)−b₁₂(i)|≤1','i=S require |b₉(i)−b₁₃(i)|≤1',
                'n=2x−300','m=300−x and for m=300−x+d','max_i b₉(i)−min_i b₉(i)≤8'])
            # Keep the two outside records as actual vertices. Distances in this
            # graph are bounds in units of the original comparison tolerance.
            def extremum(L,R,S):
                edges=[(d,i)for d,k,b in [(12,0,L),(13,S,R)]for i in range(k,k+b)]
                G={(d,i):set()for d in (9,12,13)for i in range(d)}
                for d,i in edges:
                    assert 0<=i<=55
                    u,v=(9,i%9),(d,i%d)
                    G[u].add(v);G[v].add(u)
                assert all(1<=len(v)<=2 for (d,j),v in G.items()if d!=9)
                def bfs(root):
                    D={root:0};Q=[root]
                    for i in Q:
                        for j in G[i]:
                            if j not in D:D[j]=D[i]+1;Q.append(j)
                    assert len(D)==len(G)
                    return D
                D=[bfs((9,i))for i in range(9)]
                rows=[[ds[9,i]for i in range(9)]for ds in D]
                assert sorted(r.count(2)for r in rows)==[1,1,2,2,2,2,2,3,3]
                assert sum(r.count(4)for r in rows)==22
                bound=max(max(r)for r in rows)
                dist=D[next(i for i,r in enumerate(rows)if max(r)==bound)]
                # An attaining example for every comparison scheme, including its
                # early entries and both peaks. Check each original divisibility.
                blocks={}
                for d in (9,12,13):
                    seq=[1]*327
                    seq[300]=seq[300+2*d]=64
                    seq[180:236]=[10+dist[d,i%d]for i in range(56)]
                    for i in range(56-d):
                        x=180+i;n=2*x-300
                        assert 0<=n<180
                        seq[n]=64-seq[x] or 64
                    for i in range(56-d):
                        x=180+i;n=2*x-300
                        for m in (300-x,300-x+d):
                            assert seq[n+2*m]==64 and (seq[n]+seq[n+m])%seq[n+2*m]==0
                    assert min(seq)>0 and max(seq)<=64
                    blocks[d]=seq[180:236]
                assert all(abs(blocks[9][i]-blocks[d][i])<=1 for d,i in edges)
                assert max(blocks[9])-min(blocks[9])==bound
                return bound
            def solve(line):
                h=int(re.search(r'h=(\d+)',line)[1])
                wins=[]
                for S in (27+h,39-h):
                    ok=[]
                    for key,s in choices.items():
                        L,R=map(int,re.search(r'\(L,R\)=\((\d+),(\d+)\)',s).groups())
                        if extremum(L,R,S)<=8:ok.append(key)
                    assert len(ok)==1
                    wins.append(ok[0])
                assert wins[0]!=wins[1]
                return wins[int(alt)]
        else:raise KeyError(a['name'])
        return ''.join(solve(line)for line in a['opening'])
    return check(spec)


def r55_leanc(spec):
    def check(a):
        from itertools import product,permutations,combinations
        from fractions import Fraction as F
        import re
        history='\n'.join(a.get('history',[])) or a.get('recap','')
        choices=a['options']
        if a['name']=='scaledfibers':
            old='Put A(p,q)=25h(q,p) and B(p,q)=(−24p+7q,7p+24q).'
            other='Put A(p,q)=25h(q,p) and B(p,q)=(−24p−7q,−7p+24q).'
            alt=other in history
            if history:assert (old in history)!=alt and all(x in history for x in [
                'S(I,J)={x : xJ⊆xI}','z_U eᵢ=uᵢ','B(u₁)−A(u₂)','B(u₂)−A(u₃)','P(p,q)=(p−q,p+q)','P U T_Rᵀ'])
            def det(a,b):return a[0]*b[1]-a[1]*b[0]
            def lift(a):return (a[0]**2,a[0]*a[1],a[1]**2)
            def solve(line):
                h=int(re.search(r'h=(−?1)',line)[1].replace('−','-'));winners=[]
                for j in (7,-7):
                    def A(p,q):return (25*h*q,25*h*p)
                    def B(p,q):return (-24*p+j*q,j*p+24*q)
                    def fg(a):return (det(a,A(*a)),det(a,B(*a)))
                    def belongs(a,b):
                        u,v,w=[(a[0]*i,a[1]*i)for i in b]
                        return det(a,B(*u))==det(a,A(*v)) and det(a,B(*v))==det(a,A(*w))
                    # The two quadrics F,G are independent combinations of
                    # p²−q²,2pq. These have no common nonzero rational root.
                    assert det((25*h,0),(j,24))
                    assert {F(fg((p,j*q//7))[1],fg((p,j*q//7))[0])for p,q in [(3,1),(2,-1)]}=={-1,1}
                    ok=[]
                    for key,text in choices.items():
                        i,k,l,m=map(int,re.findall(r'-?\d+',text.replace('−','-')))
                        assert i+m==0 and i*m-k*l==576
                        def R(v):return (i*v[0]+k*v[1],l*v[0]+m*v[1])
                        assert all(det(R((1,s)),(1,-s))==0 for s in (-1,1))
                        # Projective agreement is a homogeneous quartic. Five
                        # distinct slopes suffice to certify the polynomial identity.
                        errors=[]
                        for p,q in [(1,t)for t in range(-2,3)]+[(0,1),(3,1),(2,-1)]:
                            a=(p,q);pa=(p-q,p+q);v=fg(a)
                            assert any(v) and belongs(a,lift(v))
                            err=det(R(v),fg(pa))
                            assert belongs(pa,lift(R(v)))==(err==0)
                            errors.append(err)
                        if not any(errors[:5]):
                            assert not any(errors)
                            ok.append(key)
                        else:assert errors[2]  # the exhibited rank-one counterexample
                    assert len(ok)==1
                    winners.append(ok[0])
                assert winners[0]!=winners[1]
                return winners[int(alt)]
        elif a['name']=='orbitwindows':
            old='The sensor displacement is c=h/6.'
            alt='The sensor displacement is c=(5−2h)/8.' in history
            if history:assert (old in history)!=alt and all(t in history for t in [
                'f(x f(y²))=f(y) f(f(x²))','g(t)=f(exp(2^(t/2)))','−1≤t≤3',
                'M=½∫g(t)dt','A=½∫(t−1)g(t)dt','D=½∫(t−1−c)²g(t)dt','M=1, A=a and D=1+q'])
            # Folding any g(t+2)=g(t) adds the centered integrands at t,t+2.
            # Verify their coefficient vectors as degree-two polynomials.
            def add(p,q):return tuple((x+y)/2 for x,y in zip(p,q))
            def moment(z):return (z*z,2*z,F(1))
            def solve(line):
                h=int(re.search(r'h=(\d+)',line)[1]);winners=[]
                for c in (F(h,6),F(5-2*h,8)):
                    assert add(moment(-1-c),moment(1-c))==(1+c*c,-2*c,1)
                    ok=[]
                    for key,s in choices.items():
                        u,v=map(F,re.search(r'=\((\d+/\d+),(\d+/\d+)\)',s).groups())
                        # For fixed mass and mean, the interval minimizes centered
                        # second moment. The gap is the excess over this minimum.
                        gap=v-((u+F(1,2)-c)**3-(u-F(1,2)-c)**3)/3
                        assert abs(u)<=F(1,2) and 0<c<F(1,2)
                        assert 0<=v-F(1,12)<=(c+F(1,2))**2
                        # Without periodicity two width-one intervals suffice.
                        assert F(1,4)<1+gap<=(F(3,2)-abs(u))**2
                        assert (u-c)**2+1+gap+F(1,12)==1+v
                        if gap<0:
                            # The remaining pair is bracketed continuously by
                            # widths 3/4 and 1 with the same first moment.
                            assert abs(u)/F(3,4)+F(1,2)<=1
                            def D(m):return m+((u/m+m/2-c)**3-(u/m-m/2-c)**3)/3
                            assert D(F(3,4))<1+v<D(F(1))
                        else:
                            half=F(1,2)
                            d2=v-(u-c)**2-half**2/12
                            assert F(1,16)<=d2<=(F(3,4)-abs(u))**2
                            assert 2*half*u==u and 2*half*((u-c)**2+d2+half**2/12)==v
                            ok.append(key)
                    assert len(ok)==1
                    winners.append(ok[0])
                assert winners[0]!=winners[1]
                return winners[int(alt)]
        elif a['name']=='sharedcut':
            old='The scale factor is r=2^h.'
            alt='The scale factor is r=2^(1−2h).' in history
            if history:assert (old in history)!=alt and all(t in history for t in [
                'L=log m, y=mL and T=m²/L','K=⌊m(2+(4 log L+z)/L)⌋',
                'G(m,a)+G(a,b)+(N−b+1)exp(y/b)','G(u,v)=exp(y/u)(1+uv/y)',
                'N=⌊r m^(3/2)/2⌋','(3/2)T','N=⌊m^(7/4)⌋','[2+4 log((r+2)L)/L]T'])
            def solve(line):
                h=int(re.search(r'h=(\d+)',line)[1]);wins=[]
                for r in (2**h,F(2)**(1-2*h)):
                    ok=[]
                    for key,spec in choices.items():
                        n,v=re.search(r'z=(?:(\d+) )?log (\d+)',spec).groups()
                        # Factor exp(z) exactly to get the critical tail multiplier.
                        E=int(v)**int(n or 1);s=1
                        while s**4<E:s+=1
                        assert s**4==E
                        # G(m,K)/T tends to two. With b=K the last exponential
                        # has m-exponent 1/2. Its normalized term is critical in I
                        # and divergent in II; either case forces the side to cut.
                        tau=F(1,2)
                        assert 2>F(3,2) and F(3,2)+tau==2<F(7,4)+tau
                        fixed_tail=F(r,2*s)
                        limit=F(3,2)-fixed_tail
                        before=limit>1
                        if before:
                            u=(limit+1)/2
                            assert 1<u<2 and 1/u-1<0 and u+fixed_tail<F(3,2)
                        else:
                            assert 1+fixed_tail>=F(3,2)
                            if limit==1:
                                # With w=log(sL)>=1, 2w²/(L+2w)>=1/L. In the
                                # tail lower bound use sqrt(m)>12(L+1)/r, valid
                                # eventually, and exp(t)>=1+t. The positive 1/L
                                # coefficient strictly beats the floor/count loss.
                                assert fixed_tail>F(3*r,12*s)
                        # In II after removing the common 4 log L term, compare
                        # logs by exponentiation. At equality (L-1)/m is positive.
                        after=E<(r+2)**4
                        if after:
                            b=F(5)
                            assert b>2 and tau+1<2 and F(7,4)+1/b<2
                        else:assert E>=(r+2)**4
                        assert before or after
                        if before and after:ok.append(key)
                    assert len(ok)==1
                    wins.append(ok[0])
                assert wins[0]!=wins[1]
                return wins[int(alt)]
        else:raise KeyError(a['name'])
        return ''.join(solve(line)for line in a['opening'])
    return check(spec)


def r55_leand(spec):
    def check(a):
        from itertools import product,permutations,combinations
        from fractions import Fraction as F
        import re
        history='\n'.join(a.get('history',[])) or a.get('recap','')
        choices=a['options']
        if a['name']=='waveorders':
            old='The extra factors are B(z)=W(ω^h z⁴) W(η^h z³).'
            alt='The extra factors are B(z)=W(ω^(2h) z⁴) W(η^(3h) z³).' in history
            if history:assert (old in history)!=alt and all(s in history for s in [
                'ξ=exp(πi/6), ω=exp(2πi/3), η=exp(πi/4)','W(z)=3+4z+3z²',
                'W(ω^a z⁴) for a=0,1,2','W(η^b z³) for b=1,3,5,7','A(E)B(E)x','(M_j x)ₘ=ξ^(jm) x_{−m}'])
            # Write a root as lambda^u exp(2πi v), with a fixed logarithm of
            # lambda. Non-torsion makes equality exactly equality of u and v mod 1.
            assert [k*(4-k)for k in (1,2,3)]==[3,4,3]
            assert (-4)%3 and all((-4*w-9*u)%3 for u in range(3)for w in (1,2))
            def roots(k,den,b):
                return {(F(sign,k),((r-F(b,den))/k)%1)for r in range(k)for sign in (-1,1)}
            A=set()
            for k,d,I in [(4,3,(0,1,2)),(3,8,(1,3,5,7))]:
                for b in I:
                    U=roots(k,d,b)
                    assert len(U)==2*k and not A&U
                    A|=U
            assert len(A)==48
            def solve(line):
                h=int(re.search(r'h=(−?1)',line)[1].replace('−','-'));answers=[]
                for a,b in [(h,h),(2*h,3*h)]:
                    B=roots(4,3,a)|roots(3,8,b)
                    assert B<=A and len(B)==14
                    wins=[]
                    for key,s in choices.items():
                        j='₀₁₂₃₄₅₆₇₈₉'.index(s.split('M')[1][0])
                        assert ('ξ^m.' if j==1 else f'ξ^({j}m).') in s
                        def move(z):return (-z[0],(F(j,12)-z[1])%1)
                        assert {move(z)for z in A}==A and all(move(move(z))==z for z in A)
                        if all(move(z)in B for z in B):wins.append(key)
                        else:assert any(move(z)in A-B for z in B)
                    assert len(wins)==1
                    answers.append(wins[0])
                assert answers[0]!=answers[1]
                return answers[int(alt)]
        elif a['name']=='triplescales':
            from math import factorial,comb,gcd
            old='Set L=2²⁶·3¹²·(2+h).'
            alt='Set L=2²⁶·3¹²·(3−h).' in history
            if history:assert (old in history)!=alt and all(t in history for t in [
                'S_N(v)=∑_{i=1}^N 1/(vᵢ vᵢ₊₁ vᵢ₊₂)','F_m(t)=(t+1)(t+2)⋯(t+m)',
                'q₃ₖ₊₁=F_u(k)','q₃ₖ₊₂=F_v(k+1)','q₃ₖ₊₃=F_w(k)','S_N(a)=L S_N(q)','integer N≥2'])
            def rise(m,t):return factorial(m)*comb(m+t,m)
            def fixed(m,start):
                # The leading forward difference is constant for the monic
                # degree-m product. Every value is divisible by m! independently.
                V=[rise(m,start+i)for i in range(m+1)];d=0
                for v in V:d=gcd(d,v)
                while len(V)>1:V=[b-a for a,b in zip(V,V[1:])]
                assert V==[d] and d==factorial(m)
                return d
            def solve(line):
                h=int(re.search(r'h=(\d+)',line)[1]);wins=[]
                for r in (2+h,3-h):
                    L=2**26*3**12*r;ok=[]
                    for key,s in choices.items():
                        u,v,w=map(int,re.search(r'=\((\d+),(\d+),(\d+)\)',s).groups())
                        a,b,c=[fixed(j,k)for j,k in [(u,1),(v,2),(w,0)]]
                        D=a*b*c
                        assert 6*D%L==0
                        # The two adjacent binomials from a common block have
                        # at least one base-p units carry for every residue.
                        for p in (2,3):
                            for k,j in product(range(p),(u,w)):
                                assert k+j%p>=p or (k+1)%p+v%p>=p
                        for k in (0,1):assert comb(k+1+v,v)%6==0
                        def entries(i):
                            k,r=divmod(i,3)
                            return rise((u,v,w)[r],k+(r==1))
                        q=[entries(i)for i in range(18)]
                        def verify(mult,n):
                            seq=[x*mult[i%3]for i,x in enumerate(q[:n+2])]
                            assert all(z>0 and z.denominator==1 for z in seq)
                            for i in range(n):
                                assert L*seq[i]*seq[i+1]*seq[i+2]==q[i]*q[i+1]*q[i+2]
                        verify((F(1,a),F(D,L*b),F(1,c)),5)
                        if D%L==0:
                            verify((F(1,a),F(1,b),F(D,L*c)),16)
                            ok.append(key)
                        else:assert F(D,L).denominator in (2,3)
                    assert len(ok)==1
                    wins.append(ok[0])
                assert wins[0]!=wins[1]
                return wins[int(alt)]
        elif a['name']=='localresidue':
            old='Set F(X)=X+X⁷(1+X²+X³+h X⁴+5X⁶/2).'
            alt='Set F(X)=X+X⁷(1−X²+X³+h X⁴+5X⁶/2).' in history
            if history:assert (old in history)!=alt and all(t in history for t in [
                'P(F(X))=G(P(X))','P(X)=X²+∑_{j≥3} pⱼXʲ','G(Y)=Y+2Y⁴(1+tY+bY²+cY³)'])
            def inv(U):
                C=[F(1)]
                for n in range(1,len(U)):C.append(-sum(U[j]*C[n-j]for j in range(1,n+1)))
                return C[-1]
            def coeff(P,k,d):
                # p3=0, so only cubic powers of U=P/X²-1 can enter.
                n=d-2*k
                assert P.get(3,0)==0 and 0<=n<=6
                if n==0:return 1
                result=k*P.get(n+2,0)
                if n>=4:
                    w=sum(P.get(i+2,0)*P.get(n-i+2,0)for i in range(2,n-1))
                    result+=(k*(k-1)//2)*w
                if n==6:result+=(k*(k-1)*(k-2)//6)*P[4]**3
                return result
            def obstruction(V,t,b,c):
                # Direct coefficient equations, independent of Laurent substitution.
                P={2:1}
                def residual(d):
                    # In P(F)-P only one nonlinear factor of F contributes
                    # through degree 13; two can contribute at degree 14.
                    lhs=sum(p*i*V[d-i-6]for i,p in P.items()if 0<=d-i-6<=6)
                    if d==14:lhs+=1
                    return lhs-2*sum(z*coeff(P,k,d)for k,z in [(4,1),(5,t),(6,b),(7,c)]if 2*k<=d)
                assert residual(8)==0
                for d in range(9,14):P[d-6]=F(residual(d),14-d)
                err=residual(14)
                P[8]=7
                assert err==residual(14)
                return err
            def solve(line):
                h=int(re.search(r'h=(−?1)',line)[1].replace('−','-'));answers=[]
                for u in (1,-1):
                    V=[1,0,u,1,h,0,F(5,2)]
                    target=F(1,2)-inv(V)
                    excluded=[]
                    for key,s in choices.items():
                        a,b,c=map(int,re.search(r'2b=t²([+-]\d*)t([+-]\d+) and c=(\d+)',s.replace('−','-').replace('+t','+1t').replace('-t','-1t')).groups())
                        # Substitution gives c−2tb+t³ = c−a t²−b t.
                        assert a
                        for t in (-1,1):
                            z=F(t*t+a*t+b,2)
                            score=-inv([1,t,z,c])
                            assert score==c-a*t*t-b*t
                            assert obstruction(V,t,z,c)==2*(target-score)
                        if b*b+4*a*(c-target)<0:excluded.append(key)
                    assert len(excluded)==1
                    answers.append(excluded[0])
                assert answers[0]!=answers[1]
                return answers[int(alt)]
        elif a['name']=='powerkernel':
            from math import comb
            old='Set Q(X)=16X²+(b+h)X+c.'
            alt='Set Q(X)=16X²+(b−h)X+c.' in history
            if history:assert (old in history)!=alt and all(t in history for t in [
                'yⱼ>0','arbitrary complex coefficients','P(z)=z⁶[16−X²(1−X²)Q(X)]',
                'X=(z+z⁻¹)/2','P(2^(−yⱼ))/(yⱼ+1/2)|² ≤ 256 A B'])
            def solve(line):
                h=int(re.search(r'h=(−?1)',line)[1].replace('−','-'));answers=[]
                for sign in (h,-h):
                    wins=[]
                    for key,s in choices.items():
                        i,c=map(F,re.search(r'=\((-?\d+),(\d+/\d+)\)',s.replace('−','-')).groups())
                        l=i+sign
                        def Q(x):return 16*x*x+l*x+c
                        def bracket(x):return 16-x*x*(1-x*x)*Q(x)
                        assert 16>abs(l) and 16+abs(l)+abs(c)<=28
                        assert all(0<bracket(F(j,2))<=16 for j in range(-2,3))
                        # Expand the actual shift polynomial by the binomial theorem.
                        p=[F(0)]*13
                        for k,v in enumerate([16,0,-c,-l,c-16,l,16]):
                            for j in range(k+1):p[6-k+2*j]+=F(v*comb(k,j),2**k)
                        assert p==p[::-1] and sum(t*t for t in p)<256
                        # Real input: zX<=1 and (1-z²)^2<=1-z^6. On the
                        # circle, the bracket is positive and Q is convex.
                        x=-l/32
                        assert 0<abs(x)<1 and Q(x)==c-l*l/64
                        if Q(x)>=0:
                            wins.append(key)
                        else:
                            # Actual real part of the rotated finite witness,
                            # evaluated at cos(theta)=x using Chebyshev recursion.
                            H=bracket(x)
                            assert H>16
                            N=13+int(6*H/(H-16))
                            T=[F(1),x]
                            while len(T)<7:T.append(2*x*T[-1]-T[-2])
                            lower=sum(v*F(N-j,N)*T[abs(j-6)]for j,v in enumerate(p))
                            assert lower==H*F(N-6,N)>16
                    assert len(wins)==1
                    answers.append(wins[0])
                assert answers[0]!=answers[1]
                return answers[int(alt)]
        else:raise KeyError(a['name'])
        return ''.join(solve(line)for line in a['opening'])
    return check(spec)


def r55_leane(spec):
    def check(a):
        from itertools import product,permutations,combinations
        from fractions import Fraction as F
        import re
        history='\n'.join(a.get('history',[])) or a.get('recap','')
        choices=a['options']
        if a['name']=='normtransfer':
            old='Use u=1−t(t+1) and 2v=2+(h+1)t+(h−3)t².'
            alt='Use u=1−t(t−1) and 2v=2+(h−1)t+(−h−3)t².' in history
            if history:assert (old in history)!=alt and all(x in history for x in [
                'Y²+Y+(1−D)/4','K=ℚ(√2,√3)','ρ=√2+√3 and z=u√2+v√3',
                'c=t²+(1−t²)(2+√2+√3) and D=c(X−ρ)(X−z)','Nσ(f)=f·σ(f)','arbitrary W in F(X)'])
            def solve(line):
                h=int(re.search(r'h=(−?1)',line)[1].replace('−','-'));answers=[]
                for s in (1,-1):
                    one=(1,1)
                    def z(t):return (1-t*(t+s),F(2+(h+s)*t+(h*s-3)*t*t,2))
                    # Complete list of possible orbit collisions. The equations
                    # t(t+s)=0,2 have factorizations with these roots.
                    for q,roots in [(0,[0,-s]),(2,[s,-2*s])]:
                        assert sum(roots)==-s and roots[0]*roots[1]==-q and roots[0]!=roots[1]
                    assert z(0)==one and abs(z(-2*s)[1])>1
                    assert all(z(t)[0] in (-1,1)and z(t)[1] in (-1,1)and z(t)!=one for t in (-s,s))
                    wins=[]
                    for key,text in choices.items():
                        m=re.search(r'to \((−?)√2,(−?)√3\)',text)
                        g=tuple(-1 if t else 1 for t in m.groups())
                        assert g!=one
                        def act(p):return tuple(i*j for i,j in zip(g,p))
                        def roots(t):return [one,g,z(t),act(z(t))]
                        assert roots(2).count(one)==1
                        # At 0 choose the embedding sending both radicals to
                        # negative values. 1<sqrt(k)<2 for k=2,3 suffices.
                        assert all(1<k<4 for k in (2,3))
                        def negative(p):return p==(-1,-1)
                        assert negative((-1,-1))!=negative(act((-1,-1)))
                        assert roots(0).count(one)==roots(0).count(g)==2
                        failures=[]
                        for t in (-s,s,-2*s):
                            rr=roots(t)
                            if rr.count(one)==1:continue
                            # Unit multiplier and fixed product of the two
                            # linear factors give an actual square in F(X).
                            assert t*t==1 and 1-t*t==0 and z(t)==g
                            assert rr.count(one)==rr.count(g)==2 and {act(p)for p in (one,g)}=={one,g}
                            failures.append(t)
                        if not failures:wins.append(key)
                        else:assert len(failures)==1
                    assert len(wins)==1
                    answers.append(wins[0])
                assert answers[0]!=answers[1]
                return answers[int(alt)]
        elif a['name']=='extremefilter':
            from math import gcd
            old='Use B(L)=L²+3L+24.'
            alt='Use B(L)=L²−3L+24.' in history
            if history:assert (old in history)!=alt and all(x in history for x in [
                'gcd one','M divisible by 7·11·13','A(L)=L²+hL+9','T(w)=(M+wL)/(1+w)',
                'largest entry not divisible by p','at least one of T(A(L)), T(B(L))'])
            def solve(line):
                h=int(re.search(r'h=(−?1)',line)[1].replace('−','-'));answers=[]
                for b in (3,-3):
                    assert 4*9>h*h and 4*24>b*b
                    A=lambda x:x*x+h*x+9
                    B=lambda x:x*x+b*x+24
                    wins=[]
                    for key,text in choices.items():
                        p=int(re.search(r'p=(\d+)',text)[1])
                        assert p in (7,11,13)and all(p%d for d in range(2,p))
                        # Any nonzero residue can be the filter maximum. If a
                        # weight vanishes there, build its exact singleton GM.
                        def tuple_test(r,forms):
                            R=1001//p
                            L=next(R*n for n in range(1,p)if R*n%p==r)
                            D=1
                            for w in forms:
                                assert w(L)>0 and w(L)%p==0
                                D*=1+w(L)
                            M=next(L+R*D*n for n in range(1,p)if (L+R*D*n)%p==0)
                            values=[1,L,M]
                            for w in forms:
                                y=F(M+w(L)*L,1+w(L))
                                assert L<y<M and y.denominator==1 and y%p==0
                                values.append(int(y))
                            assert M==max(values) and M%1001==0 and gcd(*values)==1
                            assert max(y for y in values if y%p)==L
                        roots=[{r for r in range(1,p)if f(r)%p==0}for f in (A,B)]
                        for U,f in zip(roots,(A,B)):
                            assert U
                            tuple_test(min(U),[f])
                        common=set.intersection(*roots)
                        assert (h-b)*15%p and bool(common)==((225+(h-b)*(24*h-9*b))%p==0)
                        assert 5 not in common
                        if common:
                            tuple_test(min(common),[A,B])
                            continue
                        # No positive subset size needs to be bounded. A
                        # nonzero residue stays nonzero under powering.
                        assert all(i*j%p for i in range(1,p)for j in range(1,p))
                        for r in range(1,p):
                            w=A(r)if A(r)%p else B(r)
                            assert w*r%p
                        wins.append(key)
                    assert len(wins)==1
                    answers.append(wins[0])
                assert answers[0]!=answers[1]
                return answers[int(alt)]
        elif a['name']=='unitframes':
            old='Take δ=ω.'
            alt='Take δ=ω⁻¹.' in history
            if history:assert (old in history)!=alt and all(x in history for x in [
                '|U| is 2, 4 or 6','nonreal g in U with positive real part','ω=g²',
                'P=(−ω^h/δ,−1), Q=(−1,δ) and R=(ω^(−h)/δ,−1/δ)',
                'X=(H₁₂,H₂₀), Y=(H₀₂,H₂₁), Z=(H₁₀,H₀₁)','H₀₀=1'])
            # For either primitive sixth root g, g²=g−1. Coordinates on 1,g
            # give exact checks of the orthogonality equations.
            units=[(1,0),(0,1)]
            for _ in range(4):
                x,y=units[-1]
                units.append((-y,x+y))
            def perp(r,t):
                return all(sum(units[(i-j)%6][d]for i,j in zip(r,t))==0 for d in (0,1))
            allowed=[(0,i,j)for i,j in product(range(6),repeat=2)if perp((0,0,0),(0,i,j))]
            assert set(allowed)=={(0,2,4),(0,4,2)}
            assert all(perp(r,t)==(r!=t)for r in allowed for t in allowed)
            def ratios(X,Y,Z):
                return (X[0]-Z[0]-Y[0])%6,(Y[1]-X[1]-Z[1])%6
            def complete(X,Y,Z):
                u,v=ratios(X,Y,Z)
                assert u==v and u in (2,4)
                H=((0,Z[1],Y[0]),(Z[0],Z[0]+Z[1]-u,X[0]),(X[1],Y[1],X[1]+Y[0]-u))
                assert all(perp(r,t)for r,t in combinations(H,2))
                return H
            def solve(line):
                h=int(re.search(r'h=(−?1)',line)[1].replace('−','-'));answers=[]
                for s in (1,-1):
                    packets=dict(P=(3+2*h-2*s,3),Q=(3,2*s),R=(-2*h-2*s,3-2*s))
                    wins=[]
                    for key,text in choices.items():
                        seq=re.findall(r'[XYZ]=([PQR])',text)
                        assert sorted(seq)==list('PQR')
                        slots=[packets[i]for i in seq]
                        u,v=ratios(*slots)
                        assert {u,v}<={2,4}
                        if u==v:
                            complete(*slots)
                            wins.append(key)
                        else:
                            assert all((r[2],t[1])!=(u,v)for r,t in permutations(allowed))
                        for j in range(3):
                            # Solve independently for the two missing entries,
                            # with either orientation of the normalized matrix.
                            signs=[(1,-1),(-1,1),(-1,-1)][j]
                            for target in (2,4):
                                p=slots[:]
                                p[j]=tuple(k+z*(target-w)for k,z,w in zip(p[j],signs,(u,v)))
                                assert ratios(*p)==(target,target)
                                complete(*p)
                    assert len(wins)==1
                    answers.append(wins[0])
                assert answers[0]!=answers[1]
                return answers[int(alt)]
        else:raise KeyError(a['name'])
        return ''.join(solve(line)for line in a['opening'])
    return check(spec)


def r55_leanf(spec):
    def check(a):
        from itertools import product,permutations,combinations
        from fractions import Fraction as F
        import re
        history='\n'.join(a.get('history',[])) or a.get('recap','')
        choices=a['options']
        if a['name']=='differencepaths':
            old='Let α(t)=t−jh.'
            alt='Let α(t)=t+jh.' in history
            if history:assert (old in history)!=alt and all(x in history for x in [
                '∃p ∀i ∃x ∀j ∃y ∀k','A_t=3t, B_t=3t+1, C_t=3t+2','D=∏_{r≠s}|dᵣ−dₛ|','N=37+∏_{r≠s}|r−s|','D<X+dᵣ',
                'β(t)=i+(−1)^j(t−k) and γ(t)=t+k','d_{3+2t} from {A_{α(t)}, B_{β(t)}}',
                'd_{4+2t} from {B_{β(t)}, C_{γ(t)}}'])
            from math import prod
            N=37+prod(abs(u-v)for u,v in permutations(range(9),2))
            Z=range(3)
            def viable(h,p,i,x,j,y,k):
                reserved=[3*p,3*x+1,3*y+2]
                assert len(set(reserved))==3
                paths=[(3*((t-j*h)%3),3*((i+(-1)**j*(t-k))%3)+1,3*((t+k)%3)+2)for t in Z]
                assert sorted(sum(paths,()))==list(range(9))
                g=reserved[:]
                for path in paths:
                    R=set(reserved)&set(path)
                    if len(R)>=2:
                        assert len(set(path)-R)<2
                        return False
                    if R:
                        root=path.index(next(iter(R)))
                        g.extend(path[e] if e<root else path[e+1]for e in (0,1))
                assert sorted(g)==list(range(9))
                D=prod(abs(u-v)for u,v in permutations(g,2))
                assert sum(g)==36 and 0<D==N-37 and D<N+min(g)
                assert all(D%abs(u-v)==0 for u,v in permutations(g,2))
                return True
            def uniform(h):
                wins=[]
                for key,text in choices.items():
                    p='₀₁₂'.index(text.split('A')[1][0])
                    allowed=[]
                    for i in Z:
                        both=[]
                        for j in (0,1):
                            feasible=set()
                            for x in Z:
                                Y=[y for y in Z if all(viable(h,p,i,x,j,y,k)for k in (0,1))]
                                if Y:
                                    assert len(Y)==1
                                    feasible.add(x)
                            # If j precedes x, every opening works for all i,j.
                            assert len(feasible)==1
                            both.append(feasible)
                        allowed.append(both[0]&both[1])
                    if all(allowed):
                        assert len(set.union(*allowed))==3
                        wins.append(key)
                    else:assert all(not z for z in allowed)
                assert len(wins)==1
                return wins[0]
            answers={h:uniform(h)for h in (-1,0,1)}
            assert len(set(answers.values()))==3
            def solve(line):
                h=int(re.search(r'h=(−?1|0)',line)[1].replace('−','-'))
                return answers[-h if alt else h]
        elif a['name']=='loopfibers':
            old='Take θ(u)=4u.'
            alt='Take θ(u)=−4u.' in history
            if history:assert (old in history)!=alt and all(x in history for x in [
                'D(x)=(w,u)','M_m is the sum of w exp(imu)','A=cos(3u), B=sin(3u), U=cos(θ(u)), V=sin(θ(u)) and t=h√3',
                'w[2A+B+(2−t)U+(2t+1)V]','w[A−2B+(1+2t)U+(t−2)V]','D(T_r x)=(w,r−u)'])
            # Exact arithmetic on a + b i sqrt(3).  The signs are kept as
            # integer multipliers of 2π/3, then turned into complex rotations.
            def add(x,y):return x[0]+y[0],x[1]+y[1]
            def mul(x,y):return x[0]*y[0]-3*x[1]*y[1],x[1]*y[0]+x[0]*y[1]
            def bar(x):return x[0],-x[1]
            def phase(j):return [(1,0),(F(-1,2),F(1,2)),(F(-1,2),F(-1,2))][j%3]
            zero=(0,0)
            def winner(h,m):
                # L,N on A,B,U,V. The irrational terms are recorded as the
                # coefficients of sqrt(3), separate from the rational terms.
                L=[(2,0),(1,0),(2,-h),(1,2*h)]
                N=[(1,0),(-2,0),(1,2*h),(-2,h)]
                assert [add(add(x,x),y)for x,y in zip(L,N)]==[(5,0),zero,(5,0),(0,5*h)]
                assert [(x[0]-2*y[0],x[1]-2*y[1])for x,y in zip(L,N)]==[zero,(5,0),(0,-5*h),(5,0)]
                c=(1,-h)
                assert 1+3*h*h<=4 and 2*(1+2)<9
                # d_j = sum d[r]*exp(-iru_j)/9. Orthogonality of the
                # nine roots gives the moment differences by coefficient.
                d={m:(1,0),3:(-1,h)}
                d.update({-r:bar(z)for r,z in list(d.items())})
                assert len({r%9 for r in d})==4
                def delta(q):return next((z for r,z in d.items()if (q-r)%9==0),zero)
                assert all(delta(q)==zero for q in range(-2,3))
                assert add(delta(3),mul(c,delta(m)))==zero
                wins=[]
                for key,text in choices.items():
                    j={'0':0,'−2π/3':-1,'2π/3':1}[text.split('r=')[1].rstrip('.')]
                    assert phase(3*j)==(1,0)
                    def change(q):return mul(phase(j*q),bar(delta(q)))
                    if mul(c,phase(m*j))==bar(c):
                        assert add(change(3),mul(c,change(m)))==zero
                        wins.append(key)
                    else:
                        assert all(change(q)==zero for q in range(-2,3))
                        assert add(change(3),mul(c,change(m)))!=zero
                assert len(wins)==1
                return wins[0]
            answers={h:winner(h,-4 if alt else 4)for h in (-1,0,1)}
            assert len(set(answers.values()))==3
            def solve(line):
                h=int(re.search(r'h=(−?1|0)',line)[1].replace('−','-'))
                return answers[h]
        elif a['name']=='mergecontrast':
            old='Set J=(x+y)(x−y).'
            alt='Set J=(x+y)(y−x).' in history
            if history:assert (old in history)!=alt and all(x in history for x in [
                'Uᵢ=cos((cᵢ+dᵢ)/2)','x=U₁−1/2, y=U₂−1/2, z=U₃−1/2',
                '3/2−cos cᵢ−cos dᵢ+cos(cᵢ+dᵢ)','T=4S/5+[x²+y²+h²z²+hJ−10(x+y+z)²]/40',
                'F(L)=S−L²/15','Δ≥F(L)≥T'])
            # Half of 3/2 - 2UV + 2U² - 1 equals (U-1/2)²+U(1-V).
            # Coefficients on 1,U,U²,UV.
            assert [F(3,4)-F(1,2),0,1,-1]==[F(1,4),-1+1,1,-1]
            def enough(h):
                Z=range(3);wins=[];tests=set()
                for key,text in choices.items():
                    r=re.fullmatch(r'Use F\(L\) with L=(−?)x([−+])y([−+])z\.',text)
                    w=[-1 if x=='−' else 1 for x in r.groups()]
                    assert w.count(-1)==1
                    def gap(p):
                        x,y,z=p;S=sum(t*t for t in p)
                        L=sum(p[i]*w[i]for i in Z)
                        return 120*(S-F(L*L,15)-4*F(S,5)-F(x*x+y*y+h*h*z*z+h*(x+y)*(x-y)-10*(x+y+z)**2,40))
                    e=[[int(i==j) for j in Z]for i in Z]
                    M=[[F(gap([x+y for x,y in zip(e[i],e[j])])-gap(e[i])-gap(e[j]),2)for j in Z]for i in Z]
                    assert all(M[i][i]>0 for i in Z)
                    assert all(M[i][i]*M[j][j]>M[i][j]**2 for i,j in combinations(Z,2))
                    tests.add(gap(w))
                    det=sum((-1)**sum(i>j for i,j in combinations(p,2))*M[0][p[0]]*M[1][p[1]]*M[2][p[2]]for p in permutations(Z))
                    if det>0:wins.append(key)
                    else:
                        # Witnesses lie in the open cube. Choose c=d=acos(t+1/2).
                        assert det<0
                        pt=[F(-5 if i<0 else 3,12)if not h else F(-2 if i<0 else 1,6) for i in w]
                        assert all(abs(t)<F(1,2)for t in pt) and gap(pt)<0
                assert len(tests)==1 and min(tests)>0 and len(wins)==1
                return wins[0]
            answers={h:enough(h)for h in (-1,0,1)}
            assert len(set(answers.values()))==3
            def solve(line):
                h=int(re.search(r'h=(−?1|0)',line)[1].replace('−','-'))
                return answers[-h if alt else h]
        else:raise KeyError(a['name'])
        return ''.join(solve(line)for line in a['opening'])
    return check(spec)


def r55_papera(spec):
    def signglue(spec):
        import re
        from itertools import combinations,product
        from math import prod
        h=" ".join(spec["history"]).replace("−","-")
        p,q=re.search(r"weight J is ([+-]1) in the north and ([+-]1) in the south",h).groups()
        phase=dict(north=int(p),south=int(q))
        assert sorted(phase.values())==[-1,1]
        assert "12, 13, 14, 23, 24, 34" in h
        def vals(s):
            return [tuple(map(int,r.split(',')))for r in re.findall(r"\(([-0-9,]+)\)",s.replace("−","-"))]
        a,d,x=vals(h)
        choices={k:vals(s)[0]for k,s in spec["options"].items()}
        assert len(a)==len(d)==6 and x==(7,7,5,6)
        assert set(choices.values())=={(-8,4,4,8),(4,4,-8,7),(7,5,5,-5)}
        # Rows are conditional signed imbalances. None of the keys are action labels.
        known={
            -1: {x:(-2,[-18,2,-4,20,8,16,18,14]),
                 (7,5,5,-5):(-2,[2,-12,12,6,16,2,18,12]),
                 (4,4,-8,7):(0,[0,16,-14,-2,18,14,-16,16]),
                 (-8,4,4,8):(0,[-16,-16,-14,-2,-18,2,-16,16])},
            1:  {x:(-6,[-18,-2,0,20,0,28,22,6]),
                 (7,5,5,-5):(-4,[-8,-4,10,10,26,-6,20,8]),
                 (4,4,-8,7):(-6,[-6,2,-8,12,24,28,-22,2]),
                 (-8,4,4,8):(4,[-8,-12,-18,-10,-34,6,-4,16])}}
        def detpos(A):
            # Integer symmetric elimination with exact division.
            M=[r[:]for r in A]
            prev=1
            for k in range(len(M)):
                v=M[k][k]
                assert v>0
                for i in range(k+1,len(M)):
                    for j in range(k+1,len(M)):
                        c=v*M[i][j]-M[i][k]*M[k][j]
                        assert not c%prev
                        M[i][j]=c//prev
                prev=v
        def dot(s,t):return sum(u*v for u,v in zip(s,t))
        def core(m,idx,u=0):
            signs=[(1,)+s for s in product((-1,1),repeat=len(idx)-1)]
            size=len(signs)
            mass=[16+sum(c[i]*c[j]*m[idx[i],idx[j]] for i,j in combinations(range(len(idx)),2))+u*prod(c) for c in signs]
            assert min(mass)>=0 and sum(mass)==16*size
            for i,j in combinations(range(len(idx)),2):
                assert sum(w*c[i]*c[j]for c,w in zip(signs,mass))==size*m[idx[i],idx[j]]
            return signs,mass
        def compatible(r,signs,w,z):
            return (all(abs(v)<=t for v,t in zip(z,w))and
                    all(dot(z,col)==len(signs)*v for v,col in zip(r,zip(*signs))))
        out=[]
        for premise in spec["opening"]:
            mode=phase[re.search(r"the (north|south) stratum",premise)[1]]
            m={edge:i+mode*j for edge,i,j in zip(combinations(range(4),2),a,d)}
            bounds={}
            for r,(u,z) in known[mode].items():
                signs,w=core(m,range(4),u)
                assert len(z)==8 and compatible(r,signs,w,z)
                v=tuple(1 if t>0 else -1 for t in r)
                assert prod(v)==(1 if r==x else -1)
                # 2 |sum s| = 3 + sum_{i<j} s_i s_j - prod(s)
                for s in signs:
                    t=[i*j for i,j in zip(s,v)]
                    assert 2*abs(sum(t))==3+sum(t[i]*t[j] for i,j in m)-prod(t)
                bounds[r]=prod(v)*(48+sum(v[i]*v[j]*val for (i,j),val in m.items())-2*dot(r,v))
                assert (u-bounds[r])*prod(v)<=0
            # After any removed core sign, both rows fit the same three-sign marginal.
            for keep in combinations(range(4),3):
                signs,w=core(m,keep)
                for r in known[mode]:
                    y=tuple(r[i]for i in keep)
                    assert any(compatible(y,signs,w,[dot(y,s)+k*prod(s) for s in signs])for k in range(-40,41))
            candidates=[]
            for key,y in choices.items():
                M=[[16*int(i==j) for j in range(6)]for i in range(6)]
                for (i,j),v in m.items():M[i][j]=M[j][i]=v
                for i in range(4):
                    M[i][4]=M[4][i]=x[i]
                    M[i][5]=M[5][i]=y[i]
                detpos(M)
                if bounds[y]>bounds[x]:continue
                assert known[mode][y][0]==known[mode][x][0]
                candidates.append(key)
            key,=candidates
            out.append(key)
        return "".join(out)

    def check(spec):
        return {'signglue': signglue}[spec["name"]](spec)
    return check(spec)


def r55_paperb(spec):
    def stripeports(spec):
        import re
        from itertools import combinations
        text=" ".join(spec["history"])
        shift=dict(zip(("upper","lower"), map(int,re.search(r"shift d = (\d+) for the upper port and d = (\d+) for the lower port",text).groups())))
        assert sorted(shift.values())==[0,3]
        assert all(k in text for k in ("Rᵢ − Cᵢ₊₁","Cᵢ − Lᵢ₊₁","Lᵢ − R[π(i+d)]","distinct neighbors, plus three times"))
        N=range(13)
        def parse(s):
            return [tuple(map(int,x.split(",")))for x in re.findall(r"\(([-0-9,]+)\)",s.replace("−","-"))if x.count(",")==12]
        weights=parse(text)
        assert len(weights)==2 and all(sum(w)==0 for w in weights)
        def cycles(p,start):
            unseen=set(N)
            blocks=[]
            while unseen:
                a=min(unseen)
                orbit=[]
                while a in unseen:
                    unseen.remove(a)
                    orbit.append(a)
                    a=p[(a+start)%13]
                assert a==orbit[0]
                blocks.append(frozenset(orbit))
            return blocks
        def probe(p,d):
            assert sorted(p)==list(N)
            assert len(cycles(p,d))==len(cycles(p,d+1))==1
            blocks=cycles(p,d+2)
            assert sorted(map(len,blocks))==[4,4,5]
            # Zero records are parameterized by block constants subject to a single
            # zero total. Two independent such vectors already span the space.
            vals=[]
            for a,b in combinations(blocks,2):
                R=[len(b)*(i in a)-len(a)*(i in b)for i in N]
                C,L=R[-1:]+R[:-1],R[-2:]+R[:-2]
                assert min(sum(x!=0 for x in v)for v in (R,C,L))>=8
                assert all(R[i]==C[(i+1)%13] and C[i]==L[(i+1)%13] and L[i]==R[p[(i+d)%13]]for i in N)
                # Integral scaling by 13 avoids rounding the realizing array.
                X=[[R[i]+C[j]+L[(i+j)%13]for j in N]for i in N]
                assert sum(map(sum,X))==0
                assert all(sum(X[i])==13*R[i] and sum(row[i]for row in X)==13*C[i] and
                           sum(X[j][(i-j)%13]for j in N)==13*L[i]for i in N)
                H=[3*X[i][i]+sum(X[j][k]for j in N for k in N if (j,k)!=(i,i) and
                              (i in (j,k) or (j+k-2*i)%13==0))for i in N]
                vals.append([sum(x*y for x,y in zip(w,H)) for w in weights])
            invariant=[not any(x) for x in zip(*vals)]
            for w,ok in zip(weights,invariant):
                q=[w[j]+w[(j+1)%13]+w[(7*(j+2))%13] for j in N]
                assert ok==all(sum(q[i]for i in b)==0 for b in blocks)
            return invariant,set(blocks)
        def solve(d):
            z={k:probe(parse(v)[0],d)for k,v in spec["options"].items()}
            assert all(not (a[1]&b[1]) for a,b in combinations(z.values(),2))
            assert sorted(tuple(a[0])for a in z.values())==[(False,True),(True,False),(True,True)]
            return next(k for k,(flags,_)in z.items()if all(flags))
        return "".join(solve(shift[re.search(r"(upper|lower) port",q)[1]])for q in spec["opening"])

    def check(spec):
        return {'stripeports': stripeports}[spec["name"]](spec)
    return check(spec)


def r55_paperc(spec):
    def thirdrotation(spec,show=False):
        import re
        from functools import lru_cache
        from collections import defaultdict,deque
        text=" ".join(spec["history"])
        def read(s):
            r=tuple(sorted(int(x) for x in s.split()))
            assert len(r)==len(set(r))==7
            return r
        def group(k):
            return read(re.search(k+r" has blocks (\d\d(?: \d\d){6})\.",text)[1])
        start=group("Start")
        common=group("Fixed")
        targets={key:group(key) for key in ("North","South")}
        @lru_cache(None)
        def brackets(i,j):
            if i==j:
                return [()]
            return [x+y+(i*10+j,) for k in range(i,j) for x in brackets(i,k) for y in brackets(k+1,j)]
        states=[tuple(sorted(b[:-1]))for b in brackets(1,9)]
        assert len(states)==len(set(states))==1430
        masks=defaultdict(list)
        for state in states:
            for i,x in enumerate(state):
                masks[state[:i]+state[i+1:]].append((state,x))
        g={a:{}for a in states}
        for (a,x),(b,y) in masks.values():
            g[a][x]=b
            g[b][y]=a
        assert all(len(a)==7 for a in g.values())
        def distance(t):
            dist={t:0}
            q=deque([t])
            while q:
                u=q.popleft()
                for v in g[u].values():
                    if v not in dist:
                        dist[v]=1+dist[u]
                        q.append(v)
            assert len(dist)==1430
            return dist
        def descent(v,d):
            path=[]
            while d[v]:
                x,v=next((x,w)for x,w in g[v].items()if d[w]+1==d[v])
                path.append(x)
            return path
        def action(s):
            return int(re.search(r"remove block (\d\d)\.",s)[1])
        assert len(set(map(action,spec["options"].values())))==3
        one=distance(common)
        def pick(q):
            key=re.search("North|South",q)[0]
            two=distance(targets[key])
            good=[]
            for letter,v in spec["options"].items():
                first=action(v)
                node=g[start][first]
                assert one[node]==two[node]==8
                step2=[(a,u)for a,u in g[node].items() if one[u]==two[u]==7]
                assert step2
                step3=[(a,b,w)for a,u in step2 for b,w in g[u].items() if one[w]==two[w]==6]
                if step3:
                    good.append(letter)
                if show:
                    print(key,letter,first,[(a,[b for b,w in g[u].items()if one[w]==6],[b for b,w in g[u].items()if two[w]==6]) for a,u in step2],[(a,b,descent(w,one),descent(w,two))for a,b,w in step3])
            answer,=good
            return answer
        return "".join(pick(q) for q in spec["opening"])

    def check(spec):
        return {'thirdrotation': thirdrotation}[spec["name"]](spec)
    return check(spec)


def r55_paperd(spec):
    def endpointtest(spec,show=False):
        import re
        from fractions import Fraction as F
        text=" ".join(spec["history"])
        def read(label,n,source=text):
            s=re.search(re.escape(label)+r" = \(([0-9, ]+)\)",source)[1]
            v=tuple(map(int,s.split(",")))
            assert len(v)==n and min(v)>0
            return v
        w=read("w",4)
        goals={i:read(i,5) for i in ("Core","First","Second")}
        estimates={k:read("b",5,a)for k,a in spec["options"].items()}
        assert len(set(estimates.values()))==3
        assert all(sum(b)==30 and max(b)<=10 for b in estimates.values())
        assert all(sum(t)==28 for t in goals.values())
        assert "150" in text and "zero" in text
        def test(b,t):
            a=[x-y+l+r for x,y,l,r in zip(b,t,(0,)+w,w+(0,))]
            def minors(a,w):
                d=[1,a[0]]
                for q,r in zip(a[1:],w):
                    d.append(q*d[-1]-r*r*d[-2])
                return d
            d=minors(a,w)
            right=minors(a[::-1],w[::-1])
            assert right[-1]==d[-1] and min(d[:-1]+right[:-1])>0
            assert d[-1]!=0
            # Construct the extremal vector subject to x_5=1 using the first four equations.
            u=[F(1)]
            for k in range(4):
                u.append((a[k]*u[k]-(w[k-1]*u[k-1] if k else 0))/w[k])
            assert min(u)>0
            x=[e/u[-1] for e in u]
            energy=sum((e-f)*r*r for e,f,r in zip(b,t,x))+sum(r*(e-f)**2 for r,e,f in zip(w,x,x[1:]))
            assert energy==F(d[-1],d[-2])
            assert sum(xx>yy for xx,yy in zip(b,t))>=2 and sum(xx<yy for xx,yy in zip(b,t))>=2
            if show:print(b,t,d[1:],energy)
            return energy>0
        good={key:{label for label,b in estimates.items() if test(b,t)} for key,t in goals.items()}
        assert all(len(labels)==2 for labels in good.values())
        def solve(s):
            name,=[k for k in ("First","Second") if k in s]
            winner,=good["Core"] & good[name]
            return winner
        return "".join(map(solve,spec["opening"]))

    def check(spec):
        return {'endpointtest': endpointtest}[spec["name"]](spec)
    return check(spec)


def r55_papere(spec):
    def foldcharts(spec,verbose=False):
        import re
        from itertools import product
        text=" ".join(spec["history"])
        names="ABCDEFGHIJKL"
        assert "ABCD" in text and "EFGH" in text and "IJKL" in text
        def panel(tag):
            s=re.search(tag+r" reads ([A-L]{2}(?: [A-L]{2}){5})\.",text)[1]
            q=tuple((names.index(u),names.index(v))for u,v in (p for p in s.split()))
            assert len(set(q))==6 and all(v-u==4 or v==u+1 and v%4 for u,v in q)
            return q
        def color(p):
            i=len(p)
            if i==12:
                yield p
                return
            for c in range(3):
                if (i%4 and p[-1]==c) or (i>=4 and p[-4]==c):continue
                yield from color(p+(c,))
        states=list(color((0,)))
        assert len(states)==374
        def support(tag):
            q=panel(tag)
            s={tuple((p[v]-p[u])%3 for u,v in q)for p in states}
            assert len(s)==62
            for i in range(6):
                assert len({w[:i]+w[i+1:]for w in s})==32
            if verbose:print(tag,sorted(set(product((1,2),repeat=6))-s))
            return s
        src=support("Master")
        goals={tag:support(tag)for tag in ("Maple","Cedar")}
        def action(z):
            p=tuple(int(k)-1 for k in re.search(r"order ([1-6]{6})",z)[1])
            assert sorted(p)==list(range(6))
            return {tuple(w[i] for i in p)for w in src}
        alternatives={k:action(z)for k,z in spec["options"].items()}
        def solve(s):
            tag,=[n for n in goals if n in s]
            k,=[k for k,S in alternatives.items()if S==goals[tag]]
            return k
        return "".join(map(solve,spec["opening"]))

    def check(spec):
        return {'foldcharts': foldcharts}[spec["name"]](spec)
    return check(spec)


def r55_paperg(spec):
    """Two paper adaptations. All tests depend on the supplied mathematical data."""
    import re
    from functools import lru_cache

    MIDDLES = {
        "crossingbands": ["The vertical coordinate of the centre is b=0.",
                          "The vertical coordinate of the centre is b=1."],
        "scheduleduel": ["The remaining comparison is IK.", "The remaining comparison is IJ."],
    }


    def crossingbands(opening, text, options):
        a = int(re.fullmatch(r"Set the horizontal coordinate of the centre to a=([01])\.", opening)[1])
        b = int(re.search(r"vertical coordinate of the centre is b=([01])\.", text)[1])
        assert "u²+v²=25" in text and "12x²+mxy+2y²=px+qy+r" in text
        assert "(-5,-4), (-4,0), (0,4), (4,5)" in text
        levels = tuple(map(int, re.search(r"levels for r are (\d+) and (\d+)\.", text).groups()))
        assert len(set(levels)) == 2
        turn = "use the ordered projections (−v,u)" in text
        winners = []
        for letter, action in options.items():
            m,p,q = (
                int(t) for t in re.fullmatch(r"Take \(m,p,q\) = \(([-+]\d+),(\d+),(\d+)\)\.",
                                             action.replace("−","-")).groups())
            assert 96-m*m>0 and m
            allowed = [set(),set()]
            for r in levels:
                def ellipse(u,v):
                    x,y = a+u,b+v
                    return 12*x*x+m*x*y+2*y*y-p*x-q*y-r
                # The four open quadrant arcs have opposite signs at their ends.
                assert min(ellipse(-5,0),ellipse(5,0))>0>max(ellipse(0,-5),ellipse(0,5))
                h,k = 24*a+m*b-p,4*b+m*a-q
                c = ellipse(0,0)
                # Simultaneous zeros of the two coefficients left after eliminating
                # a square would permit coincident projections. Rule out both.
                assert 10*k*k-h*k*m+(50+c)*m*m
                assert -10*h*h-k*h*m+(300+c)*m*m
                def resultant(t,vertical):
                    if vertical:
                        return (-10*t*t+k*t+300+c)**2-(25-t*t)*(m*t+h)**2
                    return (10*t*t+h*t+50+c)**2-(25-t*t)*(m*t+k)**2
                def product_on_fibre(t,s,vertical):
                    f = (lambda v: ellipse(v,t)) if vertical else (lambda v: ellipse(t,v))
                    return f(s)*f(-s)
                failed = 0
                for i in (0,1):
                    vertical = bool(i) != turn
                    signs = []
                    for t,s in ((-5,0),(-4,3),(0,5),(4,3),(5,0)):
                        x = -t if turn and i==0 else t
                        val = product_on_fibre(x,s,vertical)
                        assert val == resultant(x,vertical) and val != 0
                        signs.append(val > 0)
                    assert all(signs[j] for j in (0,2,4))
                    failed += sum(signs[1::2])
                    if not any(signs[1::2]):
                        allowed[i].add(r)
                assert failed <= 1
            assert all(allowed)  # Every offer works separately on both axes.
            common = allowed[0] & allowed[1]
            assert len(common) <= 1
            if common:
                winners.append(letter)
        unique, = winners
        return unique


    def scheduleduel(opening, text, options):
        tasks = re.search(r"eleven jobs are ([A-Z]+)\.",text)[1]
        assert len(tasks) == len(set(tasks)) == 11
        base = re.search(r"fixed comparisons are ([A-Z ]+)\.",text)[1].split()
        extra = re.search(r"remaining comparison is ([A-Z]{2})\.",text)[1]
        initial = re.fullmatch(r"Impose the comparison ([A-Z]{2})\.",opening)[1]
        pairs = base+[extra,initial]
        assert len(pairs)==len(set(pairs))==15
        assert "odd positions" in text and "even positions" in text and "at most five jumps" in text
        actions = {l:re.fullmatch(r"Begin with job ([A-Z])\.",v)[1] for l,v in options.items()}
        pred = {x:set() for x in tasks}
        for x,y in pairs:
            pred[y].add(x)
        for z in tasks:
            for x in tasks:
                if z in pred[x]:
                    pred[x] |= pred[z]
        assert all(x not in pred[x] for x in tasks)
        if "Also require U to precede H." in text:
            assert "U" in pred["H"]
        n = len(tasks)
        @lru_cache(None)
        def legal(left):
            return tuple(j for j in tasks if j in left and not (pred[j] & left))
        @lru_cache(None)
        def worst(left,last,limit):
            if not limit:
                return 0
            branches = [int(last not in pred[j])+worst(left-{j},j,limit-1) for j in legal(left)]
            return (max if (n-len(left))%2 else min)(branches)
        all_jobs = frozenset(tasks)
        assert set(legal(all_jobs))==set(actions.values())
        winners = []
        for label,x in actions.items():
            replies = legal(all_jobs-{x})
            assert set(replies)==set(actions.values())-{x}
            values = []
            for y in replies:
                left = all_jobs-{x,y}
                assert x not in pred[y]
                assert len(legal(left))==2 and sum(y in pred[z] for z in legal(left))==1
                # Each two-job history ties at all five truncated horizons 2 through 6.
                for h in range(2,7):
                    assert 1+worst(left,y,h-2)==h//2
                free, = [z for z in legal(left) if y in pred[z]]
                idle, = [z for z in legal(left) if y not in pred[z]]
                assert 1+worst(left-{free},free,3)==3 and 2+worst(left-{idle},idle,3)>=4
                values.append(1+worst(left,y,n-2))
            assert min(values)==5 and max(values) in (5,6)
            if max(values)<=5:
                winners.append(label)
        unique, = winners
        return unique


    def check(spec):
        name = spec["name"]
        text = "\n".join(spec.get("history", [])) or spec["recap"]
        assert sum(text.count(s) for s in MIDDLES[name])==1
        opts = spec["options"]
        assert len(opts)==len(set(opts.values()))==3 and len(spec["opening"])==2
        solve = {"crossingbands":crossingbands,"scheduleduel":scheduleduel}[name]
        return "".join(solve(op,text,opts)for op in spec["opening"])
    return check(spec)


def r55_paperh(spec):
    """Independent arithmetic for three paired paper adaptations. No stored labels."""
    from fractions import Fraction as F
    from functools import lru_cache
    from itertools import combinations
    import re

    MIDDLES = {
        "layerbudget": ["The second list of cutoffs is 226.", "The second list of cutoffs is 145."],
        "tariffclasses": ["The contract uses the sign ε=+1.", "The contract uses the sign ε=−1."],
        "claimwindows": ["The numerators on days 4 and 6 are 1 and 3 respectively.",
                         "The numerators on days 4 and 6 are 3 and 1 respectively."],
    }


    def layerbudget(opening,text,offers):
        first = re.fullmatch(r"The first list of cutoffs is ([1-7]{3})\.",opening)[1]
        second = re.search(r"The second list of cutoffs is ([1-7]{3})\.",text)[1]
        assert "mean 3" in text and "nonincreasing" in text and "F(j)" in text
        base = tuple(map(int,re.search(r"base weights are \(([\d,]+)\)",text)[1].split(",")))
        assert len(base)==7
        target = [x+(first+second).count(str(j))for j,x in enumerate(base,1)]
        winners = []
        for letter,action in offers.items():
            offered = tuple(map(int,re.fullmatch(r"Keep w = \(([\d,]+)\)\.",action)[1].split(",")))
            assert len(offered)==7 and min(offered)>=0
            def gap(z):
                return sum((x-y)*min(z,j) for j,(x,y) in enumerate(zip(offered,target),1))
            # The level at 7 fixes a multiple of the vanishing moment.
            a = -F(gap(7),7)
            assert a>0
            def d(z):
                return gap(z)-a*z*(6-z)
            assert min(d(F(i,2))for i in range(15))==0
            bad = []
            for j in range(7):
                # Residual on j+t equals d(j)+(d(j+1)-d(j)-a)t+a*t^2.
                t = (d(j)-d(j+1)+a)/(2*a)
                if 0<t<1 and d(j+t)<0:
                    z = j+t
                    assert 0<z<6
                    # A bounded decreasing density of mean 3 from two rectangles.
                    p = 1/(7-z)
                    assert 0<p<1 and p*z+(1-p)*7==6
                    value = p*gap(z)/z+(1-p)*gap(7)/7
                    assert value==p*d(z)/z<0
                    bad.append((z,value))
            if not bad:
                winners.append(letter)
        best, = winners
        return best


    def tariffclasses(opening,text,offers):
        forward = re.fullmatch(r"Use the (successor|predecessor) for σ\.",opening)[1]=="successor"
        eps = 1 if re.search(r"contract uses the sign ε=([+−])1\.",text)[1]=="+" else -1
        def column(k):
            v = re.search(k+r" = \(([-−0-9,]+)\)",text)[1].replace("−","-")
            return tuple(map(int,v.split(",")))
        u,v = column("u"),column("v")
        assert len(u)==len(v)==8 and "21/2+(u_i+εv_i)/32−t" in text and "21−2t" in text
        cycle = [int(t)-1 for t in re.search(r"cyclic order is (\d{6})\.",text)[1]]
        assert sorted(cycle)==list(range(6)) and "fixes 7 and 8" in text
        sigma = {x:cycle[(i+(1 if forward else -1))%6]for i,x in enumerate(cycle)}
        sigma.update({6:6,7:7})
        bonus = "Add v_i to all three rewards" in text
        # Each signal has equal mass and posterior weights 1/2 on the two
        # entries including a double count at a fixed point.
        def pay(s):
            t = sigma[s]
            extra = F(v[s]+v[t],2) if bonus else 0
            shift = F(u[s]+u[t]+eps*(v[s]+v[t]),64)
            return (extra,extra+F(21,2)+shift,extra+21)
        lines = [pay(i)for i in range(8)]
        # Test all breakpoints and all open pieces in the common refinement.
        prices = set(map(F,range(22)))|{F(21,2)}
        for rewards in lines:
            for i,j in combinations(range(3),2):
                x = (rewards[j]-rewards[i])/(j-i)
                if 0<x<21:
                    prices.add(x)
        grid = sorted(prices)
        prices.update((x+y)/2 for x,y in zip(grid,grid[1:]))
        def best(v,t):
            values = [b-i*t for i,b in enumerate(v)]
            return {i for i,z in enumerate(values)if z==max(values)}
        policy = {t:[best(v,t)for v in lines]for t in prices}
        winners = []
        for letter,action in offers.items():
            parts = re.fullmatch(r"Report the pairs (\d\d \d\d \d\d \d\d)\.",action)[1].split()
            assert sorted("".join(parts))==list("12345678")
            fail = [t for t,sets in policy.items() if any(
                not (sets[int(i)-1]&sets[int(j)-1])for i,j in parts)]
            # No loss at a whole number, at the centre, or outside the unit gap.
            assert all(10<t<11 and t!=F(21,2)for t in fail)
            if not fail:
                winners.append(letter)
        best_letter, = winners
        return best_letter


    def claimwindows(opening,text,offers):
        g = re.fullmatch(r"The numerators on days 3 and 5 are (\d) and (\d) respectively\.",opening)
        h = re.search(r"The numerators on days 4 and 6 are (\d) and (\d) respectively\.",text)
        assert "denominator 8" in text and "days 1, 2 and 7 are 1, 1 and 2" in text
        assert "13/20" in text and "last success" in text
        numer = (1,1,int(g[1]),int(h[1]),int(g[2]),int(h[2]),2)
        assert sorted(numer)==[1,1,1,1,2,3,3]
        winners = []
        short = set()
        for letter,action in offers.items():
            tickets = re.fullmatch(r"Reserve (\d{5}) and (\d{5})\.",action).groups()
            assert set("".join(tickets))==set("1234567") and all(len(set(a))==5 for a in tickets)
            # Live records whether the most recent success has a claim. A new
            # success erases that record before the next decision is taken.
            @lru_cache(None)
            def play(i,remaining,live,end,known):
                if i>end:
                    return F(int(live))
                if i==1 and known=="preview":
                    # In the relaxation the day-7 result is announced before day 1.
                    return (6*play(i,remaining,live,end,0)+2*play(i,remaining,live,end,1))/8
                p = F(known) if i==7 and known is not None else F(numer[i-1],8)
                miss = play(i+1,remaining,live,end,known)
                hit = [play(i+1,remaining,False,end,known)]
                for k,w in enumerate(remaining):
                    if str(i) in w:
                        hit.append(play(i+1,remaining[:k]+remaining[k+1:],True,end,known))
                return (1-p)*miss+p*max(hit)
            short.add(play(1,tickets,False,3,None))
            full = play(1,tickets,False,7,None)
            easier = play(1,tickets,False,7,"preview")
            assert easier>=F(13,20) and easier>=full
            if full>=F(13,20):
                winners.append(letter)
        assert len(short)==1
        winner, = winners
        return winner


    def check(spec):
        text = "\n".join(spec.get("history", [])) or spec["recap"]
        name = spec["name"]
        assert sum(text.count(s)for s in MIDDLES[name])==1
        options = spec["options"]
        assert len(options)==len(set(options.values()))==3 and len(spec["opening"])==2
        solve = {"layerbudget":layerbudget,"tariffclasses":tariffclasses,"claimwindows":claimwindows}[name]
        return "".join(solve(first,text,options) for first in spec["opening"])
    return check(spec)


def r55_paperi(spec):
    """Signed contraction bounds for cyclic polygons, computed without answer labels."""
    MIDDLES={"collapseprices":("For the second contraction retain 1456.","For the second contraction retain 1467.")}

    def check(spec):
        import re
        from itertools import combinations
        block=" ".join(spec.get("history",[])) or spec["recap"]
        assert spec["name"]=="collapseprices"
        assert sum(block.count(t) for t in MIDDLES[spec["name"]])==1
        def readone(regex,s):
            hit,=re.findall(regex,s)
            return hit
        def marks(value):
            return readone(r"retain ([1-8]{4})\.",value)
        def directed(t,k):
            # Collapse each cyclic interval onto its last vertex.
            return tuple(next((v for v in k if v>=u),k[0])for u in t)
        def value(t,k):
            ds={frozenset(directed(chord,k))for chord in t}
            return (frozenset(k[::2])in ds,frozenset(k[1::2])in ds)
        def gradient(face,mask):
            images=directed(face,mask)
            if len(set(images))<4:
                return 0
            assert len(set(images))==len(mask)==4
            return 1 if frozenset(images[1::2]) in target[mask] else -1
        def diagonals(tag):
            return readone(tag+r" has diagonals ((?:[1-8]{2} ){4}[1-8]{2})",block).split()
        left,right=diagonals("U"),diagonals("V")
        assert "at most three" in block and "six flips" in block
        y=readone(r"second contraction retain ([1-8]{4})\.",block)
        faces=[''.join(s) for s in combinations("12345678",4)]
        target={k:{frozenset(directed(edge,k))for edge in right}for k in faces}
        def check_one(x):
            good=[]
            failed=[]
            for label,text in spec["options"].items():
                masks=re.findall("[1-8]{4}",text)+[x,y]
                assert len(masks)==len(set(masks))==16 and set(masks)<=set(faces)
                tags=re.findall(r"[1-8]{4}/(AC|BD)",text)
                assert len(tags)==14
                for k,tag in zip(masks,tags):
                    assert value(right,k)==(tag=="AC",tag=="BD")
                for k in masks:
                    u,v=value(left,k),value(right,k)
                    assert sum(u)==sum(v)==1 and u!=v
                bad=[]
                common=False
                for f in faces:
                    rise=[gradient(f,k)for k in masks]
                    base=sum(rise[:-2])
                    assert max(abs(base),abs(base+rise[-1]),abs(base+rise[-2]))<=3
                    if abs(sum(rise))>3:
                        bad.append(f)
                    elif sum(abs(i)for i in rise)>3:
                        common=True
                assert common
                if bad:
                    assert len(bad)==1
                    failed.extend(bad)
                else:
                    good.append(label)
            assert len(failed)==len(set(failed))==2
            key,=good
            return key
        return "".join(check_one(marks(first))for first in spec["opening"])
    return check(spec)


def r56_aops(spec):
    MIDDLES={
        'borderfold':('The second reading has residue 0.','The second reading has residue 2.'),
        'latticemount':('The second remainder is 1.','The second remainder is 2.'),
        'gapcredit':('In the target take v=0.','In the target take v=1.'),
    }
    def check(a,diagnostic=False):
        from math import gcd
        from fractions import Fraction as Q
        from re import fullmatch
        from itertools import product
        actions=a["options"]
        opening=a["opening"]
        ctx="\n\n".join(a.get('history',[]))or a.get('recap','')
        logs=[]
        def rows(parity):
            def rec(z):
                if len(z)==6:
                    if abs(z[-1]-z[0])==1:yield z
                    return
                for v in (range(parity,5,2)if not z else (z[-1]+1,z[-1]-1)):
                    if 0<=v<=4:yield from rec(z+(v,))
            return list(rec(()))
        def analyze(alpha,beta):
            L,R=rows(0),rows(1)
            assert len(L)==len(R)==28
            # j varies over all six columns in Z/6. The edge closing each row is already checked.
            conn={x:[y for y in dst if all(abs(r-s)==1 for r,s in zip(x,y))]
                  for src,dst in [(L,R),(R,L)]for x in src}
            assert sum(len(conn[x])for x in L)==340
            def label(row):
                return ((2*row[0]+row[1]+row[2]+row[4])%3,(row[1]+2*row[2]+row[4])%3)
            def tally(h):
                tally={r:int(h(r))for r in R}
                for group in (L,R,L,R,L):
                    tally={r:sum(tally[z]for z in conn[r])for r in group}
                return tally
            final=tally(lambda r:label(r)==(alpha,beta))
            separate=[tally(lambda r:label(r)[j]==v) for j,v in enumerate((alpha,beta))]
            plain=tally(lambda r:True)
            assert sum(plain.values())==9265648 and all(z>0 for z in final.values())
            result=''
            inv=[]
            for key,text in actions.items():
                k=int(fullmatch(r'Identify by j ↦ (\d+) − j modulo 6\.',text)[1])
                assert k in (0,2,4) and k not in inv
                inv.append(k)
                def image(x):return tuple(x[(k-j)%6]for j in range(6))
                assert all(image(image(x))==x and image(x) in L and plain[x]==plain[image(x)]
                           and set(map(image,conn[x]))==set(conn[image(x)])for x in L)
                assert all(any(F[x]!=F[image(x)]for x in L)for F in separate)
                diff=[x for x in L if final[x]!=final[image(x)]]
                same={x for x in R if label(x)==(alpha,beta)}
                if not diff:
                    assert set(map(image,same))==same
                    result+=key
                if diagnostic:
                    logs.append((alpha,beta,k,len(same),len(diff),None if not diff else
                                 (diff[0],final[diff[0]],final[image(diff[0])])))
            return result
        def mount(first,second):
            N=1260
            answer=''
            for key,text in actions.items():
                u,v,d=map(int,fullmatch(r'Set ω=\((\d+)\+(\d+)i\)/(\d+)\.',text).groups())
                assert d+v-u>0 and d>0 and v>0
                feasible=[]
                for z in range(1,N):
                    y,s=divmod((u+v)*z+(v-u)*N,d+v-u)
                    if s or not 0<y<N:continue
                    x,s=divmod(d*N-u*z-v*(N-y),d)
                    if s or not 0<x<N:continue
                    assert d*(N-x)==u*z+v*(N-y)and d*(x+y-N)==v*z-u*(N-y)
                    # Determinant directly on the scaled vertices.
                    area=(N-x)*(N-y)+(x+y-N)*z
                    assert area>0 and area*N==(N-x)*(N-y)*(N-z)+x*y*z
                    tests=((x+2*y+3*z)%7==first,(3*x-y+z)%5==second,9*area<=2*N*N)
                    feasible.append((tests,(x,y,z),Q(area,N*N)))
                # Every two prescriptions are jointly attainable, for the very same similarity.
                assert all(any(all(tests[j]for j in range(3)if j!=k)for tests,_,_ in feasible) for k in range(3))
                both=[(ratio,coords)for tests,coords,ratio in feasible if tests[0] and tests[1]]
                assert len(both)==2
                best,point=min(both)
                if 9*best<=2:answer+=key
                if diagnostic:logs.append((first,second,key,point,best))
            return answer
        def gap(t,v):
            # With p=b-a and x=(c-b)/p, dropping a gives a quadratic beneath
            # (S-S1)/(p^4(1+x)), attained when a=0. Verify it directly by interpolation.
            def T(x):
                return Q((64*t-192)*x*x+(96*t*t+240*t+112*v+176)*x+
                         32*t*(t+1)*(t+2)-14*(t+v+1)**2-1,32)
            for x in range(6):
                for a0 in range(5):
                    b,c,d=a0+1,a0+1+x,a0+1+x+t
                    diff=sum(f*g**3-f**3*g for f,g in zip((a0,b,c,d),(b,c,d,a0)))
                    assert diff==(1+x)*(x*(2+x+3*a0)+t*(1+x+t)*(2+2*x+t+3*a0))
            result=''
            for key,text in actions.items():
                h=Q(fullmatch(r'Use the tangent at h=(\d+/\d+)\.',text)[1])
                def slack(x):
                    return 2*x+2*h*x-h*h+t*(1+x+t)*(2+2*x+t)-T(x)
                c=slack(0)
                a=(slack(2)-2*slack(1)+c)/2
                b=slack(1)-a-c
                assert a==6 and all(slack(k)==a*k*k+b*k+c for k in range(5))
                x=-b/(2*a)
                # Convexity implies positivity at every nonnegative integer, for all three choices.
                assert 1<x<2 and min(slack(1),slack(2))>0
                if slack(x)>=0:result+=key
                else:
                    # An interior gap for an actual ordered quadruple; only this proof estimate fails.
                    q=(0,1,1+x,1+x+t)
                    assert all(y<z for y,z in zip(q,q[1:])) and slack(x)+(x-h)**2>0
                if diagnostic:logs.append((t,v,key,x,slack(x)))
            return result
        if opening[0].startswith("The first reading"):
            name='borderfold'
            f,pattern,params=analyze,r'The first reading has residue (\d+)\.',(0,2)
        elif opening[0].startswith('The first remainder'):
            name='latticemount'
            f,pattern,params=mount,r'The first remainder is (\d+)\.',(1,2)
        else:
            name='gapcredit'
            f,pattern,params=gap,r'The last gap is t=(\d+) times the first\.',(0,1)
        before,after=MIDDLES[name]
        if ctx:assert ctx.count(before)+ctx.count(after)==1
        param=params[int(after in ctx)]
        result=[f(int(fullmatch(pattern,s)[1]),param)for s in opening]
        assert len(result)==2 and all(len(k)==1 for k in result)and len(set(result))==2
        if diagnostic:
            return ''.join(result),logs
        return ''.join(result)
    return check(spec)


def r56_aopsb(spec):
    MIDDLES={"circlepull":["The second marked point is Q=(4−9i)/97.","The second marked point is Q=(6−9i)/117."],"chorderror":["The second coefficient is v=−1/7.","The second coefficient is v=1/7."],"returnplay":["The second closed square is (8,4).","The second closed square is (4,4)."]}
    def check(a,diagnostic=False):
        from fractions import Fraction as F
        from re import fullmatch
        from functools import lru_cache
        from itertools import product
        actions=a['options']
        ctx='\n\n'.join(a.get('history',[]))or a.get('recap','')
        logs=[]
        def unpack(name):
            orig,change=MIDDLES[name]
            if ctx:assert ctx.count(orig)+ctx.count(change)==1
            return change if change in ctx else orig
        def pull(first,middle):
            def invert(s):
                x,y,t=map(int,fullmatch(r'The (?:first|second) marked point is [PQ]=\((\d+)−(\d+)i\)/(\d+)\.',s.replace('−i','−1i')).groups())
                return F(x*t,x*x+y*y),F(y*t,x*x+y*y)
            u,v=map(invert,(first,middle))
            def r2(u,v):
                area=u[0]*v[1]-u[1]*v[0]
                assert area
                return sum((a-b)**2 for a,b in zip(u,v))/(4*area**2)
            valid=[]
            for k,s in actions.items():
                a,b,c,d,t=map(int,fullmatch(r'Take M = \[\[(-?\d+), (-?\d+)\], \[(-?\d+), (-?\d+)\]\] / (\d+)\.',s.replace('−','-')).groups())
                def act(z):return ((a*z[0]+b*z[1])/t,(c*z[0]+d*z[1])/t)
                assert a*d-b*c==t*t and act((F(2),F(1)))==(2,1)
                delta=r2(act(u),act(v))-r2(u,v)
                logs.append((k,u,v,delta))
                if not delta:valid.append(k)
            return valid
        def knight(first,middle):
            def square(s):
                r,c=map(int,fullmatch(r'The (?:first|second) closed square is \((\d+),(\d+)\)\.',s).groups())
                return 10*r+c
            blocks=frozenset([71,81,92,95,97,square(first),square(middle)])
            @lru_cache(None)
            def jumps(x,turn):
                r,c=divmod(x,10)
                return tuple(10*i+j for h,k in product((1,-1),repeat=2)
                             if 1<=(i:=r+h*(1+turn))<=9 and 1<=(j:=c+k*(2-turn))<=7)
            def test(v,banned,revisit=False):
                @lru_cache(None)
                def success(x,visited,turn,left):
                    if not left:return True
                    return (all if turn else any)(success(y,visited if revisit else visited|{y},1-turn,left-1+turn)
                                                   for y in jumps(x,turn)if y not in visited)
                mask=banned if revisit else banned|{43,v}
                assert v in jumps(43,0) and v not in banned
                assert len([z for z in jumps(v,1)if z not in mask])>=2
                assert success(v,mask,1,4)
                return success(v,mask,1,5)
            valid=[]
            for k,s in actions.items():
                i,j=map(int,fullmatch(r'Begin by moving to \((\d+),(\d+)\)\.',s).groups())
                z=10*i+j
                assert test(z,blocks,True)
                won=test(z,blocks)
                logs.append((blocks,z,won))
                if won:valid.append(k)
            return valid
        def chord(first,middle):
            p,q=(F(fullmatch(r'The (?:first|second) coefficient is [uv]=([−+\d/]+)\.',s)[1].replace('−','-'))for s in (first,middle))
            good=[]
            for k,s in actions.items():
                grid=fullmatch(r'Take the internal nodes \(([^)]+)\) / 40\.',s)[1].replace('−','-')
                nodes=[F(-1)]+[F(int(t),40)for t in grid.split(', ')]+[F(1)]
                assert len(nodes)==5 and len(set(nodes))==5 and sorted(nodes)==nodes and sum(nodes)==F(3,20)
                def test(l,r):
                    scale=F(111*945,(99-l)*(99-r))
                    a=p*q+scale
                    b=p+q-scale*(l+r)
                    c=1+scale*l*r
                    f=lambda z:a*z*z+b*z+c
                    for z in (F(-1),F(-1,2),F(0),F(1,2),F(1)):
                        assert not l<=z<=r or f(z)>0
                    candidates=[l,r]
                    if a>0 and l<-b/(2*a)<r:candidates.append(-b/(2*a))
                    return min((f(z),z)for z in candidates)
                m,z=min(test(l,r)for l,r in zip(nodes,nodes[1:]))
                logs.append((p,q,k,m,z))
                if m>=0:good.append(k)
            return good
        if a["opening"][0].startswith("The first marked"):
            fn,key=pull,'circlepull'
        elif a["opening"][0].startswith("The first coefficient"):
            fn,key=chord,'chorderror'
        elif a["opening"][0].startswith("The first closed"):
            fn,key=knight,'returnplay'
        else:raise ValueError("unknown condition")
        middle=unpack(key)
        out=[fn(s,middle)for s in a["opening"]]
        assert len(out)==2 and all(len(x)==1 for x in out)and len(set(x[0] for x in out))==2
        answer=''.join(x[0]for x in out)
        return (answer,logs)if diagnostic else answer
    return check(spec)


def r56_aopsc(spec):
    MIDDLES={"foldchart":["The second coordinate of C is y=5.","The second coordinate of C is y=7."],"linkedturns":["The second parameter of the blue board is v=21.","The second parameter of the blue board is v=43."],"pairedclasses":["The fixed adjacent pair starts at 2.","The fixed adjacent pair starts at 6."]}
    def check(a,diagnostic=False):
        from fractions import Fraction as F
        from re import fullmatch
        from functools import lru_cache
        from itertools import product
        actions=a['options']
        ctx='\n\n'.join(a.get('history',[]))or a.get('recap','')
        logs=[]
        def unpack(name):
            orig,change=MIDDLES[name]
            if ctx:assert ctx.count(orig)+ctx.count(change)==1
            return change if change in ctx else orig
        def chart(first,middle):
            x=int(fullmatch(r'The first coordinate of C is x=(\d+)\.',first)[1])
            y=int(fullmatch(r'The second coordinate of C is y=(\d+)\.',middle)[1])
            r=F(y-1,x-1)
            # In centered coordinates the other parameterization is S(h,k)=(-k/r,-r*h).
            def other(h,k):
                return -k/r,-h*r
            def coord(h,k):
                u=h-F(1,2*(y-1))
                v=k-F(1,2*(x-1))
                return u+(x-1)*u*v,v+(y-1)*u*v
            valid=[]
            for label,s in actions.items():
                rows=fullmatch(r'Set s=(\d+)U([+-]\d*)V and t=(\d+)U([+-]\d*)V\.',s.replace('−','-'))
                m,n,p,q=[int(v+'1' if v in ('+','-') else v)for v in rows.groups()]
                assert abs(m*q-n*p)==96
                def energy(h,k):
                    u,v=h+2*k,2*h-k
                    return (m*u+n*v)**4+(p*u+q*v)**4
                # Check the entire family where S sends the displacement to its negative.
                for j in (1,2,-1):
                    h,k=j,r*j
                    assert other(h,k)==(-h,-k) and coord(h,k)==coord(-h,-k)
                    assert energy(h,k)==energy(-h,-k)
                # The difference is homogeneous quartic, so five slopes certify a polynomial identity.
                diffs=[]
                for j in range(-2,3):
                    h,k=other(1,j)
                    assert coord(h,k)==coord(1,j)
                    diffs.append(energy(h,k)-energy(1,j))
                logs.append((x,y,label,diffs))
                if not any(diffs):valid.append(label)
            return valid
        def linked(first,middle):
            a=int(fullmatch(r'The first parameter of the blue board is u=(\d+)\.',first)[1])
            b=int(fullmatch(r'The second parameter of the blue board is v=(\d+)\.',middle)[1])
            def trail(board):
                seq=[]
                p,q,r=sorted(board)
                assert p+q==r
                while p:
                    seq.append(r%2)
                    x,y,z=sorted((p,q,q-p))
                    assert x+y==z and z<r
                    p,q,r=x,y,z
                assert q==r
                return tuple(seq)
            blue=trail((a,b,abs(a-b)))
            assert blue and blue[0]==1
            valid=[]
            for label,s in actions.items():
                old=int(fullmatch(r'Replace (\d+) on the red board\.',s)[1])
                ns=[8,47,69]
                ns.remove(old)
                assert old!=abs(ns[0]-ns[1])
                red=trail(ns+[abs(ns[0]-ns[1])])
                assert len(red)==12 and red[:3]==(1,1,1)
                def moves(i,j):
                    if i<len(red):yield i+1,j
                    if j<len(blue):yield i,j+1
                    if i<len(red) and j<len(blue) and red[i]==blue[j]:yield i+1,j+1
                @lru_cache(None)
                def win(i,j):
                    return any(not win(*z) for z in moves(i,j))
                replies=[z for z in moves(0,0)if not win(*z)]
                logs.append((a,b,label,red,blue,replies))
                if not replies:valid.append(label)
            return valid
        def cover(first,middle):
            x=int(fullmatch(r'The residue for the period-eight class is (\d+)\.',first)[1])
            y=int(fullmatch(r'The fixed adjacent pair starts at (\d+)\.',middle)[1])
            def pair(i,d):
                return (1<<i)|(1<<((i+d)%16))
            singles=(1,5,6,6,6)
            candidates={d:tuple(pair(i,d)for i in range(16))for d in set(singles)}
            @lru_cache(None)
            def extend(used,ds):
                if not ds:return 1
                return sum(extend(used|b,ds[1:])for b in candidates[ds[0]] if not used&b)
            valid=[]
            for label,s in actions.items():
                z=int(fullmatch(r'Place the proposed pair at (\d+) and (\d+)\.',s)[1])
                assert s=='Place the proposed pair at %d and %d.'%(z,z+1)
                occupied=pair(x,8)|pair(y,1)|pair(z,1)
                assert bin(occupied).count("1")==6
                avail=occupied
                for d in candidates:
                    for v in candidates[d]:
                        if not occupied&v:avail|=v
                assert avail==65535 and all(extend(occupied,singles[:i]+singles[i+1:])for i in range(5))
                count=extend(occupied,singles)
                assert count%6==0
                logs.append((x,y,z,count//6))
                if count:valid.append(label)
            return valid
        if a["opening"][0].startswith("The first coordinate"):
            fn,key=chart,'foldchart'
        elif a["opening"][0].startswith("The first parameter"):
            fn,key=linked,'linkedturns'
        elif a["opening"][0].startswith("The residue"):
            fn,key=cover,'pairedclasses'
        else:raise ValueError("unknown condition")
        middle=unpack(key)
        out=[fn(s,middle)for s in a["opening"]]
        assert len(out)==2 and all(len(x)==1 for x in out)and len(set(x[0] for x in out))==2
        answer=''.join(x[0]for x in out)
        return (answer,logs)if diagnostic else answer
    return check(spec)


def r56_aopsd(spec):
    MIDDLES={"tangentorder":["The second offset has k=18.","The second offset has k=28."],"budgetlemma":["The second clue is the parity of the sum of the three binary digits.","The second clue is the leftmost binary digit."]}
    def check(a,diagnostic=False):
        from fractions import Fraction as F
        from re import fullmatch
        from functools import lru_cache
        from itertools import product
        actions=a['options']
        ctx='\n\n'.join(a.get('history',[]))or a.get('recap','')
        logs=[]
        def unpack(name):
            orig,change=MIDDLES[name]
            if ctx:assert ctx.count(orig)+ctx.count(change)==1
            return change if change in ctx else orig
        def circles(first,middle):
            h=int(fullmatch(r'The first offset has h=(\d+)\.',first)[1])
            k=int(fullmatch(r'The second offset has k=(\d+)\.',middle)[1])
            if ctx:assert all(p in ctx for p in ("x₁₀−x₀=2h","x₁₂−x₂=2k","x₁₄−x₄=12","distinct circles"))
            def blocks(d):
                ways={}
                for signs in product((-1,1),repeat=len(d)):
                    row=[x*s for x,s in zip(d,signs)]
                    ways.setdefault(sum(row),[]).append(row)
                return ways
            answer=[]
            for label,desc in actions.items():
                u=list(map(int,fullmatch(r"Take u=\(([\d,]+)\)\.",desc)[1].split(',')))
                assert len(u)==15 and min(u)>0
                steps=[p*q for p,q in zip(u,u[1:])]
                f,g,m,j,l=[blocks(steps[a:b])for a,b in ((0,2),(2,4),(4,10),(10,12),(12,14))]
                cnt=raw=0
                samples=[]
                for a in f:
                    for b in g:
                        central=h-a-b
                        d=k-h+a
                        e=6-k+b
                        for seq in product(f[a],g[b],m.get(central,()),j.get(d,()),l.get(e,())):
                            path=[0]
                            for delta in sum(seq,[]):path.append(path[-1]+delta)
                            assert path[10]==h and path[12]-path[2]==k and path[14]-path[4]==6
                            raw+=1
                            if len(set(zip(path,u)))==15:
                                samples.append(path)
                                cnt+=1
                if cnt:answer.append(label)
                if diagnostic:logs.append([h,k,label,raw,cnt,samples])
            return answer
        def packets(first,middle):
            from re import findall
            first={"The first clue is the rightmost binary digit.":1,
                   "The first clue is the middle binary digit.":2}[first]
            second=dict(zip(MIDDLES["budgetlemma"],(7,4)))[middle]
            costs=[(5,4,0),(8,1,3),(7,2,3),(4,5,4),(12,5,0),(3,3,6),(7,6,0),(5,11,0)]
            if ctx:
                assert all(s in ctx for s in ("18t²","18t⁴","√3, 4, 2, d","never revised"))
                assert all(str(t).replace(" ","")in ctx for t in costs)
            def frontier(n):
                return [(p,(n*n+p-1)//p)for p in range(1,n*n+1)
                        if p==1 or (n*n+p-1)//p<(n*n+p-2)//(p-1)]
            a,b=frontier(4),frontier(2)
            groups=[tuple(i for i in range(8)if bin(i&first).count("1")%2==u and
                    bin(i&second).count("1")%2==v)for u,v in product(range(2),repeat=2)]
            assert all(len(g)==2 for g in groups)
            wins=[]
            for label,desc in actions.items():
                p,q=map(int,fullmatch(r"Reserve \((\d+),(\d+)\) for the first estimate\.",desc).groups())
                assert p*q>=3 and p+q==4
                paths=[]
                for L,R,d in costs:
                    possible=set()
                    for i,(r,s)in enumerate(a):
                        for j,(u,v)in enumerate(b):
                            x=18-p-r-u-L
                            y=18-q-s-v-R
                            if min(x,y)>=0 and x*y>=d*d:possible.add((i,j))
                    assert possible  # With full foresight every proposal survives every case.
                    paths.append(possible)
                shared=[paths[i]&paths[j]for i,j in groups]
                back=[{i for i,j in t} for t in shared]
                live=[back[h]&back[h+1]for h in (0,2)]
                if diagnostic:logs.append((first,second,label,[[a[i]for i in sorted(t)]for t in back]))
                if all(live):
                    assert not (live[0]&live[1])
                    assert not all(shared[i]&shared[i+1]for i in (0,2))
                    wins.append(label)
            return wins
        if a["opening"][0].startswith("The first offset"):
            fn,key=circles,'tangentorder'
        elif a["opening"][0].startswith("The first clue"):
            fn,key=packets,"budgetlemma"
        else:raise ValueError("unknown condition")
        middle=unpack(key)
        out=[fn(s,middle)for s in a["opening"]]
        assert len(out)==2 and all(len(x)==1 for x in out)and len(set(x[0] for x in out))==2
        answer=''.join(x[0]for x in out)
        return (answer,logs)if diagnostic else answer
    return check(spec)


def r56_hle(spec):
    """Exact offline replays of the three paired candidates. No gold or source data needed."""
    from fractions import Fraction as Q
    from functools import lru_cache
    from itertools import combinations, product
    import re

    MIDDLES = {
        "skewtorus": ("The final cycle sends the old x coordinate to the second slot.",
                      "The final cycle sends the old x coordinate to the third slot."),
        "interleavedrings": ("The top ring is fixed at mark 04.", "The top ring is fixed at mark 08."),
        "consentsurvey": ("The second closure removes pad C.", "The second closure removes pad D.")
    }


    def one(values):
        only, = values
        return only


    def numbers(s):
        return tuple(map(int,re.findall(r"[+-]?\d+",s)))


    def matrix(s,d=1):
        a=tuple(tuple(Q(x,d)for x in numbers(r))for r in s.split("/"))
        assert all(len(r)==len(a) for r in a)
        return a


    def mv(m,v):
        return tuple(sum(a*b for a,b in zip(row,v))for row in m)


    def tr(m):
        return tuple(zip(*m))


    def mul(a,b):
        return tr(tuple(mv(a,c)for c in tr(b)))


    def det(a):
        if len(a)==1:
            return a[0][0]
        return sum((-1)**j*x*det(tuple(r[:j]+r[j+1:]for r in a[1:]))for j,x in enumerate(a[0]))


    def eye(n):
        return tuple(tuple(int(i==j)for j in range(n))for i in range(n))


    def sign(x):
        assert x
        return 1 if x>0 else -1


    def skewtorus(h,opening,options):
        E,F=[matrix(s,int(d))for s,d in re.findall(r"[EF]=\[([^]]+)\]/(\d+)",h)]
        assert all(det(m)==1 and mul(m,tr(m))==eye(3)for m in (E,F))
        H=matrix(one(re.findall(r"H=\[([^]]+)\]",h)))
        (a,b),(c,d)=H
        assert det(H)==1
        inv=((d,-b),(-c,a))
        turn=one(re.findall("uses the (forward|reverse) setting",opening))
        cycle=one(re.findall("old x coordinate to the (second|third) slot",h))
        u=mv(F,mv(E if turn=="forward" else tr(E),(5,1,1)))
        i={"second":1,"third":2}[cycle]
        n=u[-i:]+u[:-i]
        assert {abs(v)for v in n}=={3}
        D=6 if "6+z" in h else 5
        assert D>3
        # For these axes the nearest surface point has z=-1-2*sqrt(2/3).
        # Its unskewed projection is a positive common factor times this sign pair.
        target=tuple(sign(x*n[2])for x in n[:2])
        pixel=mv(H,target)
        assert 4*n[2]**2>sum(x*x for x in n)  # centre ray misses
        proofs={}
        for k,s in options.items():
            M=matrix(one(re.findall(r"\[([^]]+)\]",s)))
            S=mul(mul(inv,M),H)
            assert mul(S,tr(S))==mul(S,S)==eye(2) and det(S)==-1
            assert all(sum(abs(x)for x in row)==1 for row in S)
            # A signed permutation keeps the centre, area and depth histogram.
            # Both widths agree as the stored torus is invariant under x <-> y.
            axis=mv(tr(S),(1,1))
            assert {abs(v)for v in axis}=={1}
            # Independent pullback of the unique nearest ray from the reference.
            nearest=mv(M,mv(H,(1,1)))
            assert (axis==target)==(nearest==pixel)
            proofs[k]=(tuple(map(int,axis)),tuple(map(int,nearest)))
        winner=one(k for k,v in proofs.items()if v[1]==pixel)
        return winner,dict(target=tuple(map(int,pixel)),nearest=proofs)


    @lru_cache(None)
    def cos_bounds(d):
        # Taylor bounds for angles 0..30 degrees. Standard Archimedean bounds
        # 223/71 < pi < 22/7 suffice. Cosine decreases across this interval.
        lo=Q(223*d,71*36)
        hi=Q(22*d,7*36)
        return (1-hi**2/2+hi**4/24-hi**6/720,1-lo**2/2+lo**4/24)


    @lru_cache(None)
    def legal(a,b,h,u,v):
        delta=min(abs(u-v),12-abs(u-v))
        lo,hi=cos_bounds(delta)
        x=a*a+b*b+h*h
        low,high=x-2*a*b*hi,x-2*a*b*lo
        assert low>=16 or high<16
        return low>=16


    def interleavedrings(h,opening,options):
        base=int(one(re.findall(r"bottom ring is fixed at mark (\d+)\.",opening)))
        top=int(one(re.findall(r"top ring is fixed at mark (\d+)\.",h)))
        end=Q(one(re.findall(r"each have radius (\d+\.\d+)\.",h)))
        a,b=map(Q,one(re.findall(r"rings have radii (\d+\.\d+) and (\d+\.\d+)",h)))
        z=Q("5.49" if "5.49" in h else "5.5")
        assert 2<=z<=9 and all(4<=x<=8 for x in (a,b,end))
        assert legal(end,end,7,base,top)
        # Independent check of the exact integer thresholds used in the proof.
        for d in range(7):
            for gap in (z-2,9-z):
                assert legal(a,end,gap,0,d)==(d>=3)
                assert legal(b,end,gap,0,d)==(d>=2)
            assert legal(a,b,0,0,d)==(d>=5)
        proofs={}
        for k,s in options.items():
            marks=numbers(s)
            inner,outer=marks[:4],marks[4:]
            assert len(set(inner))==len(set(outer))==4 and all(0<=x<12 for x in marks)
            central={(i,j)for i,j in product(inner,outer)if legal(a,b,0,i,j)}
            assert len(central)==5
            below={(i,j)for i,j in product(inner,outer)if legal(a,end,z-2,i,base)
                                                       and legal(b,end,z-2,j,base)}
            above={(i,j)for i,j in product(inner,outer)if legal(a,end,9-z,i,top)
                                                       and legal(b,end,9-z,j,top)}
            assert min(len(central&below),len(central&above))>=2 and below&above
            # Exact witnesses after each individual clearance is dropped. The
            # remaining products for a wrong fixture all collide in the middle.
            joint=central&below&above
            assert all(legal(a,b,0,i,j)==((i,j)in joint)for i,j in below&above)
            proofs[k]=dict(bottom_only=sorted(central&below),top_only=sorted(central&above),
                           both_ends=sorted(below&above),survivors=sorted(joint))
        winner,i,j=one((k,i,j)for k,t in proofs.items()for i,j in t["survivors"])
        return winner,proofs


    @lru_cache(None)
    def layouts(pad_rows,first,second,target):
        area={}
        p={}
        grant={}
        for letter,x,y,digits in pad_rows:
            x,y=int(x),int(y)
            assert 0<=x<=12 and 0<=y<=11
            ds=(x,y,12-x,11-y)
            assert ds.count(0)<=1 and all(g==0 or g>=2 for g in ds)
            area[letter]=2 if 0 in ds else 4
            p[letter]=(x,y)
            grant[letter]=set(digits)
        assert len(p)==12 and len(set(p.values()))==12
        def apart(x,y):
            return (p[x][0]-p[y][0])**2+(p[x][1]-p[y][1])**2>=16
        result={}
        for S in ("1","2","3","4","5","6","12","13","24","35","46","56"):
            eligible=sorted(x for x in p if x not in (first,second)and set(S)<=grant[x])
            rows=["".join(t)for t in combinations(eligible,4)]
            separated={t for t in rows if all(apart(i,j)for i,j in combinations(t,2))}
            enough={t for t in rows if sum(area[i]for i in t)>=target}
            joint=separated&enough
            # If full disks were counted, every separated quartet would suffice.
            assert separated and enough and target<=16
            if len(S)==1:
                assert {"1":"EGHI","2":"FGHI","3":"FGHI","4":"EFHI","5":"EFHI","6":"FGHI"}[S]in joint
            elif not joint:
                assert "".join(eligible)in ("GHIJL","FHIJL","FHIJK")
                assert sum(area[x]==4 for x in eligible)==3 and not apart("I","J")
            result[S]=dict(legal=min(joint,default=None),pads="".join(eligible),
                           whole_disk=min(separated),no_spacing=min(enough))
        return result


    def consentsurvey(h,opening,options):
        first=one(re.findall("first closure removes pad ([AB])",opening))
        second=one(re.findall("second closure removes pad ([CD])",h))
        pad_rows=tuple(re.findall(r"([A-L]) \((\d+),(\d+)\) ([1-6]+)",h))
        target=13 if r"13\pi" in h else 14
        assert r"14\pi" in h
        rows=layouts(pad_rows,first,second,target)
        yes={q:set(ds)for q,ds in re.findall(r"[Ss]urvey ([XYZ]) (?:returns yes )?for ([1-6]{3})",h)}
        assert set(yes)==set("XYZ")
        proofs={}
        universe=set("123456")
        for k,proposal in options.items():
            root=one(re.findall("Begin with survey ([XYZ])",proposal))
            paths=[]
            for reply in (yes[root],universe-yes[root]):
                assert len(reply)==3
                policies={}
                for q in sorted(set(yes)-{root}):
                    t=sorted(("".join(sorted(reply&yes[q])),"".join(sorted(reply-yes[q]))),key=len)
                    assert list(map(len,t))==[1,2]
                    assert all(rows[s]["whole_disk"] and rows[s]["no_spacing"]for s in t)
                    leaf={s:rows[s]["legal"]for s in t}
                    policies[q]=leaf
                paths.append(policies)
            moves=[{q for q,out in p.items()if all(out.values())}for p in paths]
            assert any(moves) and not moves[0]&moves[1]
            proofs[k]=dict(probe=root,after_yes=paths[0],after_no=paths[1],
                           strategy=tuple(sorted(w)for w in moves))
        return one(k for k,c in proofs.items() if all(c["strategy"])),dict(tree=proofs,layouts=rows)


    def replay(a):
        h="\n\n".join(a["history"])
        key=a["name"]
        assert sum(h.count(m)for m in MIDDLES[key])==1
        solve={"skewtorus":skewtorus,"interleavedrings":interleavedrings,"consentsurvey":consentsurvey}[key]
        return [solve(h,s,a["options"])for s in a["opening"]]


    def check(a):
        return "".join(k for k,proof in replay(a))
    return check(spec)


def r56_hleb(spec):
    """Offline proof replays for integral monodromy, moment interpolation and periodic forcing."""
    from fractions import Fraction as Q
    from itertools import combinations, product
    from math import gcd
    import re

    MIDDLES = {
        "integralreturns": ("The exchange consists of L followed by U.",
                            "The exchange consists of U followed by L."),
        "movingwindows": ("The second scale exponent b is 21.",
                          "The second scale exponent b is 27."),
        "periodicforcing": ("The second observation is 2U - V = 1.",
                            "The second observation is 2U + V = -1.")
    }


    def one(xs):
        item, = xs
        return item


    def sign(x):
        assert x
        return 1 if x>0 else -1


    def monodromy(word):
        # Branch values of normalized arsinh at the end of each imaginary stem,
        # measured in units of pi*i. Twice that value minus f is the other sheet.
        limits={"U":Q(1,2),"L":Q(-1,2)}
        s,k=1,0
        trace=[]
        for w in word:
            # The inverse circuit has exactly the same involution.
            assert 2*limits[w]-(2*limits[w]-1)==1
            k+=s*int(2*limits[w])
            s=-s
            trace.append((s,k))
        # Check the same lift by cancelling adjacent equal letters in the
        # reflection group, then reducing each alternating pair to a period.
        reduced=[]
        for w in word:
            if reduced and reduced[-1]==w:
                reduced.pop()
            else:
                reduced.append(w)
        assert not len(reduced)%2 and s==1
        assert k==(len(reduced) if not reduced or reduced[0]=="U" else -len(reduced))
        return k,trace


    def integralreturns(h,opening,options):
        start="".join(one(re.findall("opening pair consists of ([UL]) followed by ([UL])",opening)))
        mid="".join(one(re.findall("exchange consists of ([UL]) followed by ([UL])",h)))
        assert "one U" in h and "L, U, U" in h
        assert sorted(start)==sorted(mid)==list("LU")
        word=start+"U"+mid+"LUU"
        k,trajectory=monodromy(word)
        # Actual weak witnesses retain the two winding counts, fixed bridge
        # and closing leg. Changing the order in the pairs changes the lift.
        orientation=-1 if "Reverse the direction" in h else 1
        winds=lambda w:tuple(orientation*w.count(t) for t in "UL")
        alts=[a+"U"+b+"LUU"for a,b in product(("UL","LU"),repeat=2)]
        cert={}
        for key,text in options.items():
            v=int(one(re.findall(r"f\(z\)([+-]\d+)\\pi i",text)))
            # Even multiples preserve both sinh and cosh. The derivative sign
            # agrees with the square-root parity and the whole derivative germ.
            assert v%2==sum(winds(word))%2==0
            witness=next(w for w in alts if monodromy(w)[0]==v and winds(w)==winds(word))
            cert[key]=dict(local_path=witness,wind=winds(witness),error_at_zero=v-k)
        return one(t for t,w in cert.items()if w["error_at_zero"]==0),dict(path=word,lift=trajectory,checks=cert)


    def intersection(line1,line2):
        a,b,c=map(Q,line1)
        x,y,z=map(Q,line2)
        div=a*y-b*x
        assert div
        u,v=(c*y-b*z)/div,(a*z-c*x)/div
        assert a*u+b*v==c and x*u+y*v==z
        return u,v


    def common_label(lines):
        # Remove one report. Both remaining weights can equal one with
        # positive integer labels along a subsequence of integer powers.
        x,y=intersection(*lines)
        L=x.denominator*y.denominator//gcd(x.denominator,y.denominator)
        assert min(x,y)>0 and (L*x).denominator==(L*y).denominator==1
        return x,y,L


    def movingwindows(h,opening,options):
        a=int(one(re.findall("first scale exponent a is ([0-9]+)",opening)))
        b=int(one(re.findall("second scale exponent b is ([0-9]+)",h)))
        assert "U=r^2s/N^a" in h and "V=rs^2/N^b" in h and "r^p s^q/N^d" in h
        assert r"N^{-1/2}" in h and r"N^{-3}" in h and "2/3" in h
        threshold=Q(3,4)if "3/4" in h else Q(2,3)
        assert 0<threshold<1
        checks={}
        for key,text in options.items():
            p,q,d=map(int,re.findall(r"[+-]?\d+",text))
            props=((2,1,a),(1,2,b),(p,q,d))
            weak=tuple(common_label(z)for z in combinations(props,2))
            alpha,beta=intersection((2,1,p),(1,2,q))
            diff=d-alpha*a-beta*b
            sig=sign(diff)
            # A signed power combination of weights cancels both labels.
            # Taking absolute powers of the selected reports or their inverses
            # gives the Holder exponents. All inputs have bound N^(-1/2).
            powers=(-sig*alpha,-sig*beta,sig)
            total=sum(abs(v) for v in powers)
            vec=tuple(sum(w*s for w,s in zip(powers,column))for column in zip(*props))
            assert vec==(0,0,abs(diff))
            gain=vec[2]/total
            decay=Q(1,2)+gain
            # Independent lower bound by a one-label realization on N=m^84.
            # Match equality in the two selected directions and verify all six
            # original inequalities on the resulting law.
            U=a+sign(alpha*diff)*gain
            V=b+sign(beta*diff)*gain
            x,y=intersection((2,1,U),(1,2,V))
            assert min(x,y)>0 and all((84*t).denominator==1 for t in (x,y,decay))
            exponents=[i*x+j*y-k for i,j,k in props]
            assert all(abs(v)==gain for v in exponents)
            assert all(-decay+s*v<=Q(-1,2)for s in (1,-1)for v in exponents)
            assert decay>=Q(3,4)
            checks[key]=dict(rate=decay,holder=powers,label=(x,y),two_report_witnesses=weak)
        return one(t for t,v in checks.items()if v["rate"]>=3),checks


    def inner(a,b):
        return a[0]*b[0]+a[1]*b[1]


    def fourth(x,y):
        norm=x*x+y*y
        cs,ss=Q(x*x-y*y,norm),Q(2*x*y,norm)
        f=(cs*cs-ss*ss,2*cs*ss)
        assert inner(f,f)==1
        return f


    def line(s):
        i,j,k=one(re.findall(r"(\d)U ([-+]) V = (-?\d+)",s))
        return int(i),1 if j=="+" else -1,int(k)


    def periodic(m,b,c,cap,vec):
        # Fourier construction of the actual periodic response X. Anti-
        # differentiating X and choosing Y(0)=1 gives the second component.
        coeff={}
        for k,(r,s)in [(1,(b,c)),(4,(cap*vec[0],cap*vec[1]))]:
            coeff[k]=intersection((2,k,r),(-k,2,s))
        return m/2,coeff[1],coeff[4]


    def periodicforcing(h,opening,options):
        early,middle=line(opening),line(h)
        assert "X'=-2X+A(t)" in h and "Y'=X" in h and r"31\pi/10" in h
        assert "2/25" in h and r"\cos(4(t-\phi))" in h
        cap=Q(7,100)if "7/100" in h else Q(2,25)
        m=Q(31,10)
        U,V=intersection(early,middle)
        b,c=2*U+V,2*V-U
        assert b*b+c*c==10
        checks={}
        for key,text in options.items():
            j,k=map(int,re.findall(r"\d+",text))
            vec=fourth(j,k)
            dc,response,high=periodic(m,b,c,cap,vec)
            assert response==(U,V) and 2*dc==m
            # Every direction passes the time samples with the full data.
            samples=tuple(m+t+cap*vec[0] for t in (b,c,-b,-c))
            assert min(samples)>0
            # Omit either observation. Project zero onto the remaining line
            # in the (b,c) plane and realize the full periodic solution.
            weak=[]
            for i,l,z in (early,middle):
                a,d=2*i+l,-i+2*l
                x,y=Q(5*z*a,a*a+d*d),Q(5*z*d,a*a+d*d)
                u,g,w=periodic(m,x,y,cap,vec)
                assert inner(g,(i,l))==z and 2*u==m
                assert x*x+y*y<=2<(m-cap)**2
                weak.append((x,y))
            # Omit only the Y increment and keep both moment observations.
            assert periodic(Q(4),b,c,cap,vec)[1]==(U,V) and (4-cap)**2>10
            # At the time opposite the fundamental vector the fourth harmonic
            # contributes cap*q. Compare to sqrt(10) by squaring positives.
            q=inner(fourth(b,c),vec)
            assert m+cap*q>0
            margin=(m+cap*q)**2-10
            if q==1:
                # The increase at displacement t is at least
                # (sqrt(10)-16*cap)*(1-cos(t)).
                assert margin>0 and (16*cap)**2<10
            else:
                assert q<=Q(1,2) and margin<0
            checks[key]=dict(samples=samples,one_observation=weak,no_increment=(4,b,c),
                             response=(dc,response,high),phase=q,squared_margin=margin)
        return one(t for t,w in checks.items()if w["squared_margin"]>0),dict(input=(m,b,c),checks=checks)


    def replay(a):
        h="\n\n".join(a["history"])
        name=a["name"]
        assert sum(h.count(v)for v in MIDDLES[name])==1
        solve={"integralreturns":integralreturns,"movingwindows":movingwindows,
               "periodicforcing":periodicforcing}[name]
        return [solve(h,s,a["options"])for s in a["opening"]]


    def check(a):
        return "".join(k for k,cert in replay(a))
    return check(spec)


def r56_hlec(spec):
    """Replay the three HLE families from their visible conditions without gold.
    The analytic reduction, projection identity and elementary cut proof are
    given in the author notes. This module recomputes the finite certificates.
    """
    from fractions import Fraction as Q
    from functools import lru_cache
    from itertools import combinations, product
    from math import gcd
    import re


    MIDDLES = {
        "tailpools": ("The second calibration pool is 1467.", "The second calibration pool is 1245."),
        "contrastsectors": ("The last instruction uses buttons 345.", "The last instruction uses buttons 135."),
        "lockedarcs": ("The entries for WX are 01 in that order.", "The entries for WX are 10 in that order.")
    }


    def one(values):
        value, = values
        return value


    def dot(a,b):
        return sum(x*y for x,y in zip(a,b))


    def independent_rows(rows):
        data=[list(map(Q,row))for row in rows]
        pivots=[]
        for j in range(len(data[0])):
            r=len(pivots)
            t=next((i for i in range(r,len(data))if data[i][j]),None)
            if t is None:
                continue
            data[r],data[t]=data[t],data[r]
            data[r]=[w/data[r][j]for w in data[r]]
            for i in range(len(data)):
                if i!=r and data[i][j]:
                    data[i]=[x-data[i][j]*y for x,y in zip(data[i],data[r])]
            pivots.append(j)
        return data[:len(pivots)],pivots


    def rank(rows):
        return len(independent_rows(rows)[1])


    def primitive(v):
        den=1
        for x in v:
            den=den*x.denominator//gcd(den,x.denominator)
        z=tuple(int(x*den)for x in v)
        k=0
        for x in z:
            k=gcd(k,x)
        assert k
        return tuple(x//k for x in z)


    def kernel(rows):
        data,piv=independent_rows(rows)
        variables=range(len(rows[0]))
        values=[primitive(tuple(-data[piv.index(i)][j]if i in piv else Q(i==j)for i in variables))
                for j in variables if j not in piv]
        assert all(dot(x,y)==0 for x in values for y in rows)
        return values


    def indicator(s):
        assert len(set(s))==len(s) and set(s)<=set("12345678")
        return tuple(int(i in s)for i in "12345678")


    def vsum(v):
        return sum(map(abs,v))


    @lru_cache(None)
    def calibrate(scales,pools,factor):
        # The derivative coefficient left after cancellation is a nonzero
        # constant times sum_j w_j log(d_j). Test a rational kernel basis.
        rows=[indicator("12345678")]+[indicator(g)for g in pools]
        u,v=kernel(rows)
        assert rank(rows)==6
        common=(-3,1,1,1,1,1,1,-3)
        assert all(dot(common,r)==0 for r in rows)
        # At most three active entries cannot give a nonzero test. The distinct
        # binary column profiles give distinct cube vertices, no three collinear.
        assert len(set(zip(*rows)))==8
        exps=tuple(tuple(int(d%p==0)for d in scales)for p in (2,3,5))
        assert all(d==2**x*3**y*5**z for d,x,y,z in zip(scales,*exps))
        coef=lambda x:tuple(dot(x,r)for r in exps)
        assert coef(common)==(0,0,0)
        # Find a small second witness. Selecting a short vector is for readable
        # replay only. The universal test below runs on the full kernel basis.
        choices=(primitive(tuple(i*a+j*b for a,b in zip(u,v)))
                 for i,j in product(range(-4,5),repeat=2) if i or j)
        other=min((z for z in choices if any(x!=z[1]*y for x,y in zip(z,common))),
                  key=lambda z:(sum(bool(k)for k in z),vsum(z),z))
        assert rank([common,other])==2
        assert all(dot(other,r)==0 for r in rows)
        # Dividing by the absolute sum gives a permitted unit-norm contrast.
        # All contrast directions pass the unperturbed tail check and the
        # common derivative log(n) check, because both use only the total.
        for w in (u,v,common,other):
            assert not sum(w) and not coef(w)[2] and factor in (1,2)
            assert sum(abs(Q(x,vsum(w)))for x in w)==1
        exact=not any(coef(u)+coef(v))
        assert exact==(not any(coef(other)))
        return rows,dict(rank=6,ordinary_tail=True,common=common,second=other,
                         log_exponents=coef(other),uniform=exact)


    @lru_cache(None)
    def shared_checks(pools_a,pools_b):
        rows=[indicator("12345678")]+[indicator(g)for g in pools_a+pools_b]
        return rank(rows)


    def tailpools(h,opening,options):
        early=one(re.findall(r"first calibration pool is (\d{4})\.",opening))
        middle=one(re.findall(r"second calibration pool is (\d{4})\.",h))
        scales=tuple(map(int,one(re.findall(r"d=\(([0-9,]+)\)",h)).split(",")))
        assert "1357" in h and r"R'_{d_j n}(0)" in h and "n^{-3/2}" in h
        factor=2 if "Double all eight cutoffs" in h else 1
        proofs={}
        groups=[]
        for letter,text in options.items():
            pair=one(re.findall(r"Add pools (\d{4}) and (\d{4})\.",text))
            pools=("1357",early,middle)+pair
            groups.append(pools)
            _,proofs[letter]=calibrate(scales,pools,factor)
        # Every vector eligible for two proposals is proportional to the
        # common good contrast. A single counterexample cannot refute both.
        assert all(shared_checks(x,y)==7 for x,y in combinations(groups,2))
        return one(k for k,p in proofs.items()if p["uniform"]),proofs


    BLOCKS="PQRST"
    PARITIES=tuple(product((0,1),repeat=5))


    def profile_choices(raw):
        p=one(re.findall(r"Use the sector marked ([P-T])\.",raw))
        return {tuple(int(letter!=c)for letter in BLOCKS)for c in p}


    def combined(chart,keys):
        assert set(keys)<=set("12345")
        return "".join(b for b in BLOCKS if sum(b in chart[int(t)-1]for t in keys)%2)


    def passes(v,buttons,odd):
        return sum(v[BLOCKS.index(j)]for j in buttons)%2==odd


    def impulse_check(allowed):
        # A fixed block parity has four choices among subsets of its
        # three factors. No tables of length 32768 need to be materialized.
        assert len(allowed)*4**5==1024 and min(map(sum,allowed))>=4
        # Kernel between a run and a run differing in 1 or 2 coordinates
        # vanishes, because some block is only partly changed.
        for parity in (0,1):
            for dist in (1,2):
                vals=[(-1)**sum(bits[:dist])for bits in product((0,1),repeat=3)if sum(bits)%2==parity]
                assert len(vals)==4 and sum(vals)==0
        # Energy for a unit impulse in the normalized mean-square convention.
        return Q(len(allowed)*4**5,2**30)


    def contrastsectors(h,opening,options):
        mode=one(re.findall("active chart is (Amber|Green)",opening))
        assignments=one(re.findall(mode+r" assigns ([P-T, ]+)\.",h))
        charts=tuple(assignments.split(", "))
        assert len(charts)==5 and all(len(set(s))==len(s)for s in charts)
        last=one(re.findall("last instruction uses buttons ([0-9]+)",h))
        assert all(x in h for x in ("12","234","35","123"))
        acts=tuple((combined(charts,buttons),parity)for buttons,parity
                   in (("12",0),("234",0),("35",1),("123",1),(last,1)))
        surviving={v for v in PARITIES if all(passes(v,s,k)for s,k in acts)}
        point=impulse_check(surviving)
        assert point==Q(1,2**20)
        # Independently compose the five signed averages in the run basis.
        # A code is the set of blocks simultaneously reversed at this stage.
        stencil={frozenset():Q(1)}
        for bits,k in acts:
            new={}
            for flip,value in stencil.items():
                for active in (0,1):
                    t=flip^frozenset(bits)if active else flip
                    new[t]=new.get(t,0)+(-1)**(active*k)*value/2
            stencil=new
        assert len(stencil)==32 and sum(v*v for v in stencil.values())/2**15==point
        for v in PARITIES:
            mult=sum(w*(-1)**sum(v[BLOCKS.index(i)]for i in rev)for rev,w in stencil.items())
            assert mult==int(v in surviving)
        checks={}
        filters=[]
        for key,text in options.items():
            target=profile_choices(text)
            assert impulse_check(target)==point
            local=tuple(passes(one(target),u,v)for u,v in acts)
            assert all(local[:3])
            filters.append(local)
            # A wrong sector contains a specific degree-four product killed by an operation.
            missing=sorted(target-surviving)
            assert len(missing)==len(surviving-target)<=1
            witness=None if not missing else "".join(k+"1" for k,j in zip(BLOCKS,missing[0])if j)
            checks[key]=dict(rank=1024,all_low_degrees=True,impulse=point,
                             radius_one=True,passes=local,rejected_product=witness)
        assert tuple(map(sum,zip(*filters)))==(3,3,3,2,2)
        return one(k for k,c in checks.items()if not c["rejected_product"]),dict(actions=acts,checks=checks)


    def transpose(table):
        return tuple(map("".join,zip(*table)))


    def signature(table):
        return sorted((s.count("0"),s.count("1"),s.count("?"))for s in table)


    def cut_tests(table):
        wanted=tuple(5-s.count("1")for s in table)
        copies=transpose(table)
        budgets=tuple(5-s.count("1")for s in copies)
        assert sum(wanted)==sum(budgets)
        assert all(0<d<row.count("?")for d,row in zip(wanted,table))
        slacks=[]
        for size in range(1,11):
            def slack(I):
                need=sum(wanted[i]for i in I)
                cap=sum(min(b,sum(row[i]=="?"for i in I))for b,row in zip(budgets,copies))
                return cap-need
            slacks.append(min((slack(group),tuple(i+1 for i in group))
                              for group in combinations(range(10),size)))
        # The first three levels contain 10 + 45 + 120 = 175 nonempty sets.
        assert all(value>=0 for value,I in slacks[:3])
        return slacks


    def explicit_witness(table):
        rowset={2,3,5,6,7}
        colset={2,4,5,7,8}
        A=[list(row)for row in table]
        assert A[2][3]in "?0" and A[9][8]=="?"
        A[2][3]=A[9][8]="0"
        rd=[5-s.count("1")for s in A]
        cd=[5-s.count("1")for s in transpose(A)]
        for t in (True,False):
            I=[i for i in range(10)if (i in rowset)==t]
            J=[j for j in range(10)if (j in colset)==t]
            assert sorted(rd[i]for i in I)==sorted(cd[j]for j in J)==[2,2,3,3,3]
            for i,j in product(I,J):
                assert A[i][j]=="?"
                A[i][j]=str(int(rd[i]==cd[j]))
        witness=tuple(map("".join,A))
        assert all(s.count("0")==s.count("1")==5 for s in witness+transpose(witness))
        assert all(x=="?"or x==y for a,b in zip(table,witness)for x,y in zip(a,b))
        return witness


    @lru_cache(None)
    def evaluate_table(table):
        rows=cut_tests(table)
        cols=cut_tests(transpose(table))
        worst=min(rows+cols)
        # Derive independent capacity intervals across the displayed cut.
        def interval(d):
            digits=[x for i,row in enumerate(table)for j,x in enumerate(row)
                    if (i in (2,3,5,6,7))==d and (j in (2,4,5,7,8))!=d]
            return digits.count("1"),25-digits.count("0")
        p,q=interval(True),interval(False)
        ok=max(p[0],q[0])<=min(p[1],q[1])
        assert ok==(worst[0]>=0)
        if not ok:
            assert rows[4][0]<0 and cols[4][0]<0
        return dict(local_rows=tuple(x for x,i in rows[:3]),local_cols=tuple(x for x,i in cols[:3]),
                    cross=(p,q),worst_row_cut=rows[4],completion=explicit_witness(table)if ok else None)


    def lockedarcs(h,opening,options):
        uv=one(re.findall("entries for UV are ([01]{2})",opening))
        wx=one(re.findall("entries for WX are ([01]{2})",h))
        grid=tuple(re.findall(r"(?m)^([01?UVWXKLMN]{10})$",h))
        assert len(grid)==10 and all("".join(grid).count(t)==1 for t in "UVWXKLMN")
        assert grid[2][3]=="?"
        if "row 3, column 4 to 0" in h:
            grid=grid[:2]+(grid[2][:3]+"0"+grid[2][4:],)+grid[3:]
        checks={}
        sig=[]
        for k,text in options.items():
            last="".join(re.fullmatch(r"Set K=([01]), L=([01]), M=([01]), N=([01])[.]",text).groups())
            fill=str.maketrans("UVWXKLMN",uv+wx+last)
            table=tuple(t.translate(fill)for t in grid)
            sig.append((signature(table),signature(transpose(table))))
            checks[k]=evaluate_table(table)
        assert sig[0]==sig[1]==sig[2]
        return one(k for k,c in checks.items()if c["completion"]),checks


    def replay(a):
        name=a["name"]
        h="\n\n".join(a["history"])
        assert sum(h.count(s)for s in MIDDLES[name])==1
        rule={"tailpools":tailpools,"contrastsectors":contrastsectors,"lockedarcs":lockedarcs}[name]
        return [rule(h,opening,a["options"])for opening in a["opening"]]


    def check(a):
        return "".join(k for k,report in replay(a))
    return check(spec)


def r56_lean(spec):
    def check(a):
        from itertools import product,permutations,combinations
        from fractions import Fraction as F
        import re
        history='\n'.join(a.get('history',[])) or a.get('recap','')
        choices=a['options']
        if a['name']=='windowproof':
            marker='Set s=0.'
            alt='Set s=1.' in history
            if history:assert (marker in history)!=alt and all(z in history for z in [
                'f(x)=√|x−α|/√|x−β|','(1+4h)/32 and (3+4s)/32','G=(7+h+s)/20',
                'α from {−a,1+b} and β from [0,1]','I=[u,u+L]','f(x)≥G/L'])
            def solve(line):
                h=int(re.search(r'h=([01])',line)[1])
                s=int(alt);G=F(7+h+s,20)
                offsets=(F(1+4*h,32),F(3+4*s,32))
                wins=[]
                for key,text in choices.items():
                    L=F(re.search(r'L=(\d+/\d+)',text)[1])
                    q=(G/L)**2
                    assert 0<q<1 and 0<L<1
                    feasible=[]
                    for x,y in permutations(offsets):
                        # For every beta it suffices to test both endpoints
                        # of its range. Each resulting difference is affine
                        # on I, so testing u and u+L is exact.
                        def works(u,alpha):
                            return 0<=u<=1-L and all(abs(z-alpha)>=q*abs(z-beta)
                                for z,beta in product([u,u+L],[0,1]))
                        assert works(1-L,-x) and works(0,1+y)
                        # With alpha unrevealed the tight opposing endpoint
                        # inequalities constrain the same u.
                        lo=max(0,(q-x)/(1+q))
                        hi=min(1-L,(1+y)/(1+q)-L)
                        if lo<=hi:
                            assert works(lo,-x) and works(lo,1+y)
                        else:
                            assert (q-x)/(1+q)>(1+y)/(1+q)-L
                        feasible.append((lo,hi))
                    assert max(t[0]for t in feasible)>min(t[1]for t in feasible)
                    if all(u<=v for u,v in feasible):wins.append(key)
                    else:assert all(u>v for u,v in feasible)
                assert len(wins)==1
                return wins[0]
        elif a['name']=='altitudecircles':
            from math import isqrt
            marker='Set q_V=10/49.'
            alt='Set q_V=5/36.' in history
            if history:assert (marker in history)!=alt and all(z in history for z in [
                'A=(0,0), U=(1,1), V=(5,1), W=(1,5)','|YC|·|CZ|/|YZ|²=q_X',
                'E=C+u(B′−C), F=B+v(C′−B)','|B′E|·|C′F|=|BF|·|CE|','Take q_U=h.',
                'one circle of positive radius'])
            vertices=((1,1),(5,1),(1,5))
            def dot(x,y):return sum(i*j for i,j in zip(x,y))
            def point(a,X,b,Y):return tuple(a*x+b*y for x,y in zip(X,Y))
            def ratios(q):
                D=1-4*q
                assert 0<D<1
                d=F(isqrt(D.numerator),isqrt(D.denominator))
                assert d*d==D
                roots=[(1+d)/(1-d),(1-d)/(1+d)]
                assert all(r>0 and r/(1+r)**2==q for r in roots)
                return roots
            def realize(R,idx):
                # r_i=weight[i+2]/weight[i+1] (indices cyclic). Connect
                # any two ratios first, then test every requested side.
                i,j=next((i,(i+1)%3)for i in idx if (i+1)%3 in idx)
                w=[F(1)]*3
                w[(i+2)%3]=R[i]
                w[i]=R[i]*R[j]
                if any(w[(k+2)%3]!=R[k]*w[(k+1)%3]for k in idx):return False
                w=[x/sum(w) for x in w]
                Q=tuple(sum(w[k]*vertices[k][j]for k in range(3))for j in range(2))
                assert min(w)>0 and dot(Q,Q)>0
                for k in idx:
                    B,Y,Z=vertices[k:]+vertices[:k]
                    r=R[k]
                    C=point(1/(1+r),Y,r/(1+r),Z)
                    assert B[0]*C[1]!=B[1]*C[0] and dot(B,C)>0
                    Bp=point(dot(B,C)/dot(C,C),C,0,B)
                    Cp=point(dot(C,B)/dot(B,B),B,0,C)
                    assert Bp!=C and Cp!=B
                    vct=point(1,C,-1,B)
                    Ap=point(1,B,-dot(B,vct)/dot(vct,vct),vct)
                    u=w[k];v=1-u
                    assert 0<u<1 and (1-u)*(1-v)==u*v and Q==point(u,B,v,C)
                    E=point(v,C,u,Bp)
                    G=point(u,B,v,Cp)
                    assert E[0]*G[1]!=E[1]*G[0]
                    assert all(dot(P,P)==dot(Q,P)for P in (E,G,Ap))
                return True
            tested=set()
            def solve(line):
                h=F(re.search(r'h=(\d+/\d+)',line)[1])
                V=F(5,36)if alt else F(10,49)
                wins=[]
                for key,text in choices.items():
                    W=F(re.search(r'q_W=(\d+/\d+)',text)[1])
                    ok=0
                    for R in product(ratios(h),ratios(V),ratios(W)):
                        for pair in combinations(range(3),2):
                            test=tuple((i,R[i])for i in pair)
                            if test not in tested:
                                assert realize(R,pair)
                                tested.add(test)
                        possible=realize(R,(0,1,2))
                        assert possible==(R[0]*R[1]*R[2]==1)
                        ok+=int(possible)
                    if ok:wins.append(key)
                assert len(wins)==1
                return wins[0]
        elif a['name']=='geometricbridge':
            from math import isqrt,lcm
            marker='Set δ=1.'
            alt='Set δ=11/4.' in history
            if history:assert (marker in history)!=alt and all(z in history for z in [
                'P=∏ᵢ xᵢ','t=(avg (xᵢ+1)^n)^(1/n)','P≤avg (xᵢ+1+δ)^n','(m−1)²=m+δ',
                'E_λ(t)=(t−1)^(2λ)(t+δ)^(1−λ)','P^(1/n)≤E_λ(t)≤(m+δ)(t/m)^h'])
            delta=F(11,4)if alt else F(1)
            D=5+4*delta
            root=F(isqrt(D.numerator),isqrt(D.denominator))
            m=(3+root)/2
            assert root**2==D and (3-root)/2<1<m and (m-1)**2==m+delta
            def solve(line):
                h=F(re.search(r'h=(\d+/\d+)',line)[1])
                wins=[]
                for key,text in choices.items():
                    w=F(re.search(r'λ=(\d+/\d+)',text)[1])
                    assert 0<w<1 and 1+w<h
                    # Exact sign polynomial of the logarithmic derivative
                    # after multiplying by t(t-1)(t+delta).
                    a=1+w-h
                    b=2*w*delta-(1-w)-h*(delta-1)
                    c=h*delta
                    poly=lambda t:a*t*t+b*t+c
                    assert a<0 and poly(1)>0 and c>0
                    assert poly(m)==2*w*m*(m+delta)+(1-w)*m*(m-1)-h*(m-1)*(m+delta)
                    if not poly(m):wins.append(key)
                    else:
                        # An admissible input strictly breaking this bound.
                        t=m+(F(1,100)if poly(m)>0 else F(-1,100))
                        x=F(1,4);y=2*(t-1)-x
                        assert x>0 and y>0 and (x+y+2)/2==t and x*y<t+delta
                        d=lcm(w.denominator,h.denominator)
                        left=(t-1)**int(2*w*d)*(t+delta)**int((1-w)*d)
                        right=(m+delta)**d*(t/m)**int(h*d)
                        assert x*y>0 and (x*y)**d<=left and left>right
                assert len(wins)==1
                return wins[0]
        else:raise KeyError(a['name'])
        return ''.join(solve(line)for line in a['opening'])
    return check(spec)


def r56_leanb(spec):
    def check(a):
        from itertools import product,permutations,combinations
        from fractions import Fraction as F
        import re
        history='\n'.join(a.get('history',[])) or a.get('recap','')
        choices=a['options']
        if a['name']=='pathsigns':
            marker='Use γ=(1,1,1,−1,1).'
            alt='Use γ=(1,1,−1,1,1).' in history
            if history:assert (marker in history)!=alt and all(z in history for z in [
                'α=(h,h,1,−1,−1) and β=(−1,1,−1,1,−1)','αᵢaᵢ, βᵢbᵢ, γᵢcᵢ',
                'Uᵢ↦V_{π(i)}, Vᵢ↦U_{π(i)}','(cᵢ,bᵢ,aᵢ) in slot π(i)','vᵀ(M(Y)−M(X))v≥0'])
            from math import prod
            def cycle(e):
                M=[[20*int(i==j)for j in range(6)]for i in range(6)]
                for i,s in enumerate(e):M[i][(i+1)%6]=M[(i+1)%6][i]=11*s
                return M
            # Fraction-free elimination on the input block computes each
            # leading principal determinant without invoking spectral estimates.
            start=[-1]+[1]*5
            M=cycle(start)
            prev=1
            for i in range(6):
                q=M[i][i]
                assert q>0
                for j,k in product(range(i+1,6),repeat=2):
                    v=q*M[j][k]-M[j][i]*M[i][k]
                    assert v%prev==0
                    M[j][k]=v//prev
                prev=q
            assert prev==547600
            V=range(5)
            def solve(line):
                h=int(re.search(r'h=(−?1)',line)[1].replace('−','-'))
                alpha=(h,h,1,-1,-1)
                beta=(-1,1,-1,1,-1)
                gamma=(1,1,-1,1,1)if alt else (1,1,1,-1,1)
                wins=[]
                for key,text in choices.items():
                    pi=list(V)
                    for a1,a2 in re.findall(r'\((\d) (\d)\)',text):
                        x,y=int(a1),int(a2)
                        pi[x],pi[y]=pi[y],pi[x]
                    assert all(pi[pi[i]]==i for i in V)
                    edge=[(alpha[i]*gamma[j],beta[i]*beta[j],gamma[i]*alpha[j])for i,j in enumerate(pi)]
                    # Every restriction to one full path admits this local
                    # change of vertex signs. Any cycle uses at least two paths.
                    signs=[(1,x,x*y,x*y*z)for x,y,z in edge]
                    assert all(tuple(u*v for u,v in zip(s,s[1:]))==e for s,e in zip(signs,edge))
                    if len({s[-1]for s in signs})==1:
                        wins.append(key)
                        continue
                    i,j=next((i,j)for i,j in combinations(V,2)if signs[i][-1]!=signs[j][-1])
                    ratios=edge[i]+edge[j][::-1]
                    out=[x*y for x,y in zip(start,ratios)]
                    assert prod(out)==1
                    v=[1]
                    for t in out[:-1]:v.append(-t*v[-1])
                    assert [sum(x*y for x,y in zip(row,v))for row in cycle(out)]==[-2*x for x in v]
                assert len(wins)==1
                return wins[0]
        elif a['name']=='digitroots':
            from math import gcd
            marker='Require multiplicity 13 at ζ₅.'
            alt='Require multiplicity 17 at ζ₅.' in history
            if history:assert (marker in history)!=alt and all(z in history for z in [
                'eⱼ=dⱼ·37^j','∏_{j=0}^{m−1}(X^{eⱼ}−1)','base-37 digits of the degree of P must be 1047',
                'dⱼ must belong to {11,15,21,35}','Require multiplicity h at ζ₃.'])
            letters=(15,21,35,11);orders=(3,5,7)
            hit=[[int(d%r==0)for d in letters]for r in orders]
            assert hit==[[1,1,0,0],[1,0,1,0],[0,1,1,0]]
            assert all(gcd(37,r)==1 for r in orders)
            def counts(m):
                u,v,w=m
                nums=(u+v-w,u+w-v,v+w-u)
                if min(nums)<0 or any(t%2 for t in nums):return None
                xyz=tuple(t//2 for t in nums)
                unfilled=1047-sum(i*j for i,j in zip(xyz,letters))
                if unfilled<0:return None
                return xyz+(F(unfilled,11),)
            def verify(m):
                T=counts(m)
                if not T or T[-1].denominator>1:return False
                # Build an ordered list, then check separation, digit sum,
                # oddness and simple root contributions directly.
                data=[d for d,c in zip(letters,T)for _ in range(int(c))]
                deg=0;freq=[0]*3
                for j,d in enumerate(data):
                    e=d*37**j
                    assert e>deg and e%2==1
                    deg+=e
                    for i,r in enumerate(orders):freq[i]+=int(e%r==0)
                assert tuple(freq)==m and deg>0
                for d in data:
                    deg,rem=divmod(deg,37)
                    assert rem==d
                assert deg==0 and sum(data)==1047
                return True
            def solve(line):
                u=int(re.search(r'h=(\d+)',line)[1]);v=17 if alt else 13
                wins=[]
                for key,text in choices.items():
                    w=int(re.search(r'multiplicity (\d+) at ζ₇',text)[1])
                    m=(u,v,w)
                    T=counts(m)
                    assert T and min(T)>0
                    if verify(m):wins.append(key)
                    else:assert T[-1].denominator>1
                    for i in range(3):
                        b,c=m[:i]+m[i+1:]
                        partial=lambda t:m[:i]+(t,)+m[i+1:]
                        values=range(abs(b-c),b+c+1,2)
                        assert len(values)>=11
                        assert all(counts(partial(t))for t in values)
                        assert any(verify(partial(t))for t in values)
                assert len(wins)==1
                return wins[0]
        elif a['name']=='momentorder':
            marker='Use s=4.'
            alt='Use s=9.' in history
            if history:assert (marker in history)!=alt and all(z in history for z in [
                'M_r(W)=∑ W(a,k) a^(2r/5) k^(2(1−r)/5)','M_p(W)≤1 and M_q(W)≤1',
                '∑_{a^(hu) k^s ≥ T} W(a,k) ≤ T^(−2/(5(hu+s)))','[1/10,1] and [2,10]',
                'choose the second moment q anywhere in [0,1]'])
            intervals=[(F(1,10),F(1)),(F(2),F(10))]
            s=F(9 if alt else 4)
            def moment(p):return F(2,5)*p,F(2,5)*(1-p)
            def solve(line):
                h=F(re.search(r'h=(\d+)',line)[1]);wins=[]
                assert h*s>0 # monotonicity of the requested exponent split
                def request(u):
                    z=h*u/(h*u+s)
                    assert moment(z)==(2*h*u/(5*(h*u+s)),2*s/(5*(h*u+s)))
                    return z
                def interpolate(p,q,z):
                    r=F(0) if p==q else (z-p)/(q-p)
                    assert 0<=r<=1
                    assert tuple((1-r)*x+r*y for x,y in zip(moment(p),moment(q)))==moment(z)
                for key,text in choices.items():
                    p=F(re.search(r'p=(\d+/\d+)',text)[1])
                    assert min(F(3,2)-t for t in moment(p))>=F(11,10)
                    steps=[];failures=[]
                    for lo,hi in intervals:
                        L,H=request(lo),request(hi)
                        # A known u always works by choosing its own moment.
                        for u in (lo,(lo+hi)/2,hi):
                            z=request(u)
                            interpolate(p,z,z)
                        if L<p<H:
                            # If q<=p, axis 0 is controlled by p. If q>=p,
                            # axis 1 is controlled by p. The extreme q in each
                            # half and q=p suffice by affinity in q. Compare
                            # base-two exponents of the proposed atomic example.
                            for axis,extreme,u in [(0,0,hi),(1,1,lo)]:
                                mass=-moment(p)[axis]
                                assert all(mass+moment(q)[axis]<=0 for q in [p,extreme])
                                log_T=(h*u,s)[axis]
                                assert log_T>0 and mass>-2*log_T/(5*(h*u+s))
                            failures.append((L,H))
                        else:
                            q=F(0 if H<=p else 1)
                            for z in [L,H]:interpolate(p,q,z)
                            steps.append(q)
                    # No q fixed before either assignment could cover all u.
                    assert request(intervals[0][0])<p<request(intervals[1][1])
                    if not failures:
                        assert steps==[0,1]
                        wins.append(key)
                    else:assert len(failures)==len(steps)==1
                assert len(wins)==1
                return wins[0]
        else:raise KeyError(a['name'])
        return ''.join(solve(line)for line in a['opening'])
    return check(spec)


def r56_leanc(spec):
    def check(a):
        """Recompute the two decisions from the visible interventions and option contents."""
        import re
        from fractions import Fraction as F
        from itertools import product, combinations_with_replacement as multisets

        history='\n'.join(a.get('history',[])) or a.get('recap','')
        choices=a['options']
        assert len(choices)==len(set(choices.values()))==3
        def parameter(base,other,*clauses):
            old,new=(f'Use s={x}.'for x in (base,other))
            if history:
                assert history.count(old)+history.count(new)==1
                assert all(z in history for z in clauses)
            return other if new in history else base

        if a['name']=='cevians':
            s=parameter(8,7,'A=(0,0), B=(10,1), C=(6,10)','dist(A,D)=h','dist(B,E)=s',
                        'max(|x−u|,|y−v|)','strictly between','one point P')
            A,B,C=(0,0),(10,1),(6,10)
            assert B[0]*C[1]-B[1]*C[0]==94
            def dist(X,Y):return max(abs(x-y)for x,y in zip(X,Y))
            def point(X,Y,t):return tuple((1-t)*x+t*y for x,y in zip(X,Y))
            def common(weights,feet,indices):
                assert all(v>0 for v in weights)
                u,v,w=[F(x,sum(weights))for x in weights]
                P=tuple(sum(b*x for b,x in zip((u,v,w),coord))for coord in zip(A,B,C))
                return all(point((A,B,C)[i],feet[i],1-(u,v,w)[i])==P for i in indices)
            def solve(line):
                h=int(re.search(r'h=(8|9)\.',line)[1])
                # On 0<t,u<1 the active faces are 10-4t or 1+9t,
                # and 10-6u or 10u-1 (1-10u is always below s).
                ts=(F(10-h,4),F(h-1,9))
                us=(F(10-s,6),F(s+1,10))
                assert ts[0]<ts[1] and us[0]<us[1]
                winners=[]
                for key,text in choices.items():
                    length=F(re.fullmatch(r'Set dist\(C,F\)=(\d+/\d+)\.',text)[1])
                    w=10-length
                    assert 0<w<1
                    r=w/(1-w)
                    possible=[]
                    for t,u in product(ts,us):
                        assert 0<t<1 and 0<u<1
                        feet=point(B,C,t),point(A,C,u),point(A,B,w)
                        # Every option clears all three individual length tests and
                        # all three pairwise intersections even with the same feet.
                        assert tuple(map(dist,(A,B,C),feet))==(h,s,length)
                        x,y=(1-u)/u,(1-t)/t
                        assert common((x,y,1),feet,(0,1))
                        assert common((y/r,y,1),feet,(0,2))
                        assert common((x,x*r,1),feet,(1,2))
                        # AD and BE already determine a unique point in the open
                        # triangle. The final incidence fixes its remaining ratio.
                        possible.append(y/x)
                        assert common((x,y,1),feet,(0,1,2))==(r==y/x)
                    assert min(possible)<r<max(possible)
                    if r in possible:winners.append(key)
                assert len(winners)==1
                return winners[0]
        elif a['name']=='proofsplit':
            s=parameter(16,15,'K=23','{8,9,h,s,j}','j=22 or j=20','a(159)=2^159',
                        'at most five expansions','including the root','after the root split',
                        'repeated occurrences separately')
            def solve(line):
                h=int(re.search(r'h=(19|17)\.',line)[1])
                triples={k:tuple(map(int,re.fullmatch(r'Expand at \((\d+),(\d+),(\d+)\)\.',v).groups()))
                         for k,v in choices.items()}
                children=set()
                def valid(t,n):
                    return n>23 and sum(t)==n and 1<=t[0]<=t[1]<=t[2]<n
                for t in triples.values():
                    assert valid(t,159) and min(t)>23 and len(set(t))==3
                    children.update(t)
                assert len(children)==9
                def cost(base):
                    # A child costs at least one. With two expansions its leaf
                    # count is five. Check this characterization in both directions.
                    assert min(base)*3>23 and max(base)<=23
                    once={sum(t):t for t in multisets(sorted(base),3)}
                    assert once[24]==(8,8,8)
                    twice={n+x+y:tuple(sorted((n,x,y)))for n in once
                           for x,y in multisets(sorted(base),2)}
                    assert set(twice)==set(map(sum,multisets(base,5)))
                    assert all(valid(t,n)for n,t in once.items())
                    assert all(valid(t,n)and t[2]in once and t[1]<=23 for n,t in twice.items())
                    # A cost greater than two already exhausts the budget with
                    # two siblings and the root. The value 3 is a lower bound.
                    return {n:1 if n in once else 2 if n in twice else 3 for n in children}
                def total(t,c):return 1+sum(c[n] for n in t)
                common=cost((8,9,h,s))
                assert all(total(t,common)>5 for t in triples.values())
                possible=[]
                for j in (22,20):
                    c=cost((8,9,h,s,j))
                    # Each child alone can be closed with its siblings' minimum
                    # charge reserved. In this mode just one whole proposal fails.
                    assert all(1+c[n]+2<=5 for n in children)
                    charge={k:total(t,c)for k,t in triples.items()}
                    assert max(charge.values())==6
                    fits={k for k,v in charge.items()if v<=5}
                    assert len(fits)==2
                    possible.append(fits)
                assert set.union(*possible)==set(choices)
                winners=set.intersection(*possible)
                assert len(winners)==1
                return next(iter(winners))
        elif a['name']=='quarticbound':
            s=parameter(1,3,'U=2(h+s)','L=47(h−1)+49s','c₀,c₄∈[1,2]','c₁,c₃∈[1,U]',
                        'c₂∈[L,L+1]','P(x)≥m(|x|³+|x|)−n x²','every real x')
            def solve(line):
                h=int(re.search(r'h=(1|3)\.',line)[1])
                U,L=2*(h+s),47*(h-1)+49*s
                corner=1,U,L,U,1
                assert L>1 and U>1
                intervals=[(1,2),(1,U),(L,L+1),(1,U),(1,2)]
                assert intervals==intervals[::-1]
                assert all(l<=c<=r for c,(l,r)in zip(corner,intervals))
                # For y>=0 these are coefficientwise comparisons of P(±y)
                # with the single attainable lower envelope P_corner(-y).
                for i,(l,r)in enumerate(intervals):
                    for sign in (1,-1):
                        assert min(v*sign**i for v in (l,r))>=corner[i]*(-1)**i
                ok=[]
                bad=[]
                for key,text in choices.items():
                    m,n=map(int,re.fullmatch(r'Infer the bound with \(m,n\)=\((\d+),(\d+)\)\.',text).groups())
                    b=F(U+m,2)
                    d=b*b-(L+n-2)
                    # y²((y+1/y-b)²-d) is exactly the extremal gap.
                    assert [1,-2*b,b*b+2-d,-2*b,1]==[1,-U-m,L+n,-U-m,1]
                    assert b>2 and corner[0]>0
                    for y in map(F,[1,2,F(1,2),24,F(1,24)]):
                        t=y+1/y
                        rhs=m*(y**3+y)-n*y*y
                        gap=sum(c*(-y)**i for i,c in enumerate(corner))-rhs
                        assert gap==y*y*((t-b)**2-d) and gap>=0
                    # A stronger positive probe at both roots of y²−24y+1.
                    assert m*24-n>0 and (24-b)**2>=d
                    if d<=0:
                        ok.append(key)
                    else:
                        # y²-by+1=0 has positive roots. At either root the
                        # normalized extremal gap equals -d, a strict violation.
                        assert b*b>4 and b*b-(U+m)*b+L+n-2==-d
                        bad.append((b,d))
                assert len(ok)==1 and len(bad)==2
                # The two open failure intervals in t have disjoint closures.
                # No real test point, even at the sharp corner, refutes both.
                (b,d),(c,e)=bad
                q=(b-c)**2-d-e
                assert q>0 and q*q>4*d*e
                return ok[0]
        else:
            raise KeyError(a['name'])
        return ''.join(solve(line)for line in a['opening'])
    return check(spec)


def r56_leand(spec):
    def check(a):
        from itertools import combinations as choose
        import re
        opts=a["options"]
        assert len(opts)==len(set(opts.values()))==3
        history="\n".join(a.get("history",[])) or a.get("recap","")
        def parameter(first,second,*constants):
            def token(x):return "Use s="+str(x)+"."
            if history:
                assert history.count(token(first))+history.count(token(second))==1
                assert all(z in history for z in constants)
            return second if token(second)in history else first
        if a["name"]=="ramseyfiles":
            s=parameter(1,2,"1 through 1933","abc, acd, bef","a,c,d,f","a,b,c,e",
                        "at most three four-colour","at most two five-colour","1 plus the sum",
                        "single use per palette","16, 65, 326","at most four")
            letters="abcdef"
            def sets(n):return ["".join(v)for v in choose(letters,n)]
            triples,quads=sets(3),sets(4)
            parents=["".join(x for x in letters if x!=d)for d in ("acdf" if s==1 else "abce")]
            def children(x):return [x.replace(t,"")for t in x]
            bound=2
            for size,goal in enumerate((5,16,65,326,1957),2):
                bound=1+size*bound
                assert bound==goal
            assert 1+3*4==13 and bound-1933==8*(16-13)
            def solve(line):
                opening=re.fullmatch(r"The fourth certified triple is (aef|abd)\.",line)[1]
                committed={"abc","acd","bef",opening}
                minima={}
                local=[]
                for c,action in opts.items():
                    x=re.fullmatch(r"Certify the triple (bcf|bdf|ade)\.",action)[1]
                    assert x not in committed
                    child={t:(13 if t in committed or t==x else 16)for t in triples}
                    u={q:1+sum(child[t]for t in children(q))for q in quads}
                    local.append(sorted(u.values())[:3])
                    # Enumerate all six choices of two parents. Contributions
                    # from the shared children add, even across both parents.
                    lim=[]
                    for left,right in choose(parents,2):
                        savings=[(65-u[q])*sum(q in children(p)for p in (left,right))for q in quads]
                        assert min(savings)>=0
                        lim.append(bound-sum(sorted(savings)[-3:]))
                    minima[c]=min(lim)
                assert local[0]==local[1]==local[2]
                winner=[c for c,m in minima.items()if m<=1933]
                assert len(winner)==1
                return winner[0]
        elif a['name']=="wordpairs":
            import itertools
            s=parameter(3,-1,"A²=hA","B²=sB","all real square matrices","1,3,4,5",
                        "P Z Q","Q Z P")
            pairs=[("aabb","abbaab"),("ab","abaab"),("aab","ababb"),("abb","abbab"),
                   ("aab","abbaab"),("abb","aababb"),("abbb","ababb"),("aaab","abaabb")]
            if history:
                for j,(p,q)in enumerate(pairs,1):
                    assert history.count(f"{j}  {p}  {q}\n")==1
            def solve(line):
                h=int(re.fullmatch(r"Take h=(2|-2)\.",line)[1])
                def normal(w):
                    runs=[(u,len(list(seq)))for u,seq in itertools.groupby(w)]
                    assert all(t==1 for u,t in runs if u=="z")
                    scalar=1
                    for u,t in runs:
                        scalar*={"a":h,"b":s,"z":1}[u]**(t-1)
                    return "".join(u for u,t in runs),scalar
                def coefficients(marked):
                    from collections import Counter
                    assert len(marked)==4
                    terms=Counter()
                    for i,(p,q)in enumerate(pairs,1):
                        x,y=(p,q) if i in marked else (q,p)
                        w,k=normal(x+"z"+y)
                        assert w in ("abzabab","ababzab")
                        assert normal(x+y)==normal(y+x)
                        terms[w]+=k
                    return terms
                def mul(M,N):
                    return [[sum(t*r for t,r in zip(row,col))for col in zip(*N)]for row in M]
                def scale(M,t):return [[t*x for x in row]for row in M]
                # A separating 4 by 4 example for each of the four parameter pairs.
                A=scale([[1,0,0,0],[0,0,0,0],[0,0,1,0],[0,0,0,0]],h)
                B=scale([[1,0,0,0],[1,0,0,0],[0,0,2,-2],[0,0,1,-1]],s)
                Z=[[0,0,1,0]]+[[0]*4 for _ in range(3)]
                assert mul(A,A)==scale(A,h) and mul(B,B)==scale(B,s)
                X=mul(A,B)
                Y=mul(X,X)
                assert mul(mul(X,Z),Y)!=mul(mul(Y,Z),X)
                target={1,3,4,5}
                wanted=coefficients(target)
                ok=[]
                seen=[target]
                for key,opt in opts.items():
                    mask=set(map(int,re.fullmatch(r"Place P before Z on ([1-8],[1-8],[1-8],[1-8]) and Q before Z elsewhere\.",opt)[1].split(',')))
                    assert len(mask)==4 and all(len(z^mask)==4 for z in seen)
                    seen.append(mask)
                    u=coefficients(mask)
                    assert sum(u.values())==sum(wanted.values())
                    if u==wanted:ok.append(key)
                assert len(ok)==1
                return ok[0]
        else:
            raise KeyError(a['name'])
        return ''.join(solve(line)for line in a['opening'])
    return check(spec)


def r56_paper(spec):
    """Offline mathematical checks for three paired, adapted paper problems."""
    import re
    from functools import lru_cache
    from itertools import combinations

    MIDDLES = {
        "circleloss": [
            "The successive edge lengths are 12112122.",
            "The successive edge lengths are 21212121."],
        "samplebands": [
            "The unavailable site is 8.",
            "The unavailable site is 9."],
        "tilewalks": [
            "The second upper-neighbour list is cfjabkhlimedg.",
            "The second upper-neighbour list is cfjdakilbehmg."],
    }


    @lru_cache(None)
    def _extrema(p,q,lengths):
        # With the sign restrictions of any two arcs included, the drop polytope
        # remains a box intersected with sum d_i = 0. At each vertex all but at
        # most one coordinate are endpoints, so integer lengths suffice.
        C = []
        residual = 0
        for x,y in zip(p,q):
            residual += x-y
            C.append(residual)
        assert residual == 0
        def optimize(bounds):
            data = {0:(0,())}
            for c,(lo,hi) in zip(C,bounds):
                out = {}
                for total,(score,path) in data.items():
                    for d in range(lo,hi+1):
                        state = total+d
                        entry = (score+c*d,path+(d,))
                        if state not in out or entry>out[state]:
                            out[state] = entry
                data = out
            return data[0]
        n = len(lengths)
        zone = range(n)
        weak = max(optimize([(0,l) if (i-a)%n<b else (-l,0) for i,l in enumerate(lengths)])[0]
                   for a in zone for b in range(1,n))
        full,drops = optimize([(-l,l) for l in lengths])
        assert sum(drops)==0 and all(abs(x)<=l for x,l in zip(drops,lengths))
        heights = [0]
        for d in drops[:-1]:
            heights.append(heights[-1]-d)
        assert full==sum((x-y)*h for x,y,h in zip(p,q,heights))
        return weak,full


    def circleloss(op,text,options):
        p = tuple(map(int,re.fullmatch(r"The observed histogram is (\d{8})\.",op)[1]))
        lengths = tuple(map(int,re.search(r"successive edge lengths are (\d{8})\.",text)[1]))
        assert len(p)==len(lengths)==8 and sum(p)==16 and min(lengths)>0 and sum(lengths)==12
        assert "5/8" in text and "1-Lipschitz" in text
        checks = {}
        for letter,action in options.items():
            q = tuple(map(int,re.fullmatch(r"Use the estimate for (\d{8})\.",action)[1]))
            assert sorted(q)==sorted(p)
            weak,full = _extrema(p,q,lengths)
            assert weak<=10 and weak<=full
            checks[letter] = full
        good, = [k for k,z in checks.items()if z<=10]
        assert checks[good]==10 and all(10<=v<=12 for v in checks.values())
        return good


    @lru_cache(None)
    def _sample_scores(weights,blocked,first):
        # Enumerate admissible functions directly. Compare every terminal class
        # with its pointwise least and greatest member, including the endpoints.
        sites = range(1,11)
        choices = set(sites)-{first,blocked}
        worlds = []
        for a,b,c in combinations(range(1,12),3):
            if a+1==b or b+1==c:
                continue
            worlds.append(tuple(sum(j<=i for j in (a,b,c))for i in range(12)))
        assert len(worlds)==84
        @lru_cache(None)
        def split(ids,k):
            bins = {}
            for i in ids:
                bins.setdefault(worlds[i][k],[]).append(i)
            return tuple(tuple(bins[h])for h in sorted(bins))
        @lru_cache(None)
        def spread(ids):
            rows = {worlds[i]for i in ids}
            low = tuple(map(min,zip(*rows)))
            high = tuple(map(max,zip(*rows)))
            assert low in rows and high in rows
            width = sum(w*(b-a)for w,a,b in zip(weights,low[1:],high[1:]))
            twice = [a+b for a,b in zip(low,high)]
            assert twice[0]==0 and twice[-1]==6
            assert all(0<=b-a<=2 for a,b in zip(twice,twice[1:]))
            assert all(b-a<=2 for a,b in zip(twice,twice[2:]))
            assert all(sum(w*abs(2*t[j]-twice[j])for j,w in enumerate(weights,1))<=width for t in rows)
            return width
        @lru_cache(None)
        def last(ids,z):
            return max(spread(g)for g in split(ids,z))
        root = tuple(range(len(worlds)))
        branches = split(root,first)
        def after(i,y):
            return max(min(last(group,z)for z in choices-{y}) for group in split(i,y))
        adaptive = tuple(min(after(i,y)for y in choices)for i in branches)
        fixed = min(max(last(g,z)for i in branches for g in split(i,y))
                    for y,z in combinations(sorted(choices),2))
        return adaptive,fixed


    def samplebands(op,text,options):
        weights = tuple(map(int,re.fullmatch(r"The weight word is (\d{10})\.",op)[1]))
        blocked = int(re.search(r"unavailable site is (\d+)\.",text)[1])
        assert sum(weights)==20 and all(weights)
        assert "f(11)=3" in text and "no two consecutive" in text and "1/4" in text
        ok = []
        for k,action in options.items():
            first = int(re.fullmatch(r"Read f at site (\d)\.",action)[1])
            assert 1<=first<=10 and first!=blocked
            scores,fixed = _sample_scores(weights,blocked,first)
            # Radius is spread/40. Every first choice suffices at 11/40,
            # and at most one possible first reply causes failure at 1/4.
            assert fixed>10 and 10<=max(scores)<=11
            assert min(scores)<10 and sum(x>10 for x in scores)<=1
            if max(scores)<=10:
                ok.append(k)
        winner, = ok
        return winner



    def _signature(p):
        assert sorted(p)==sorted(p.values())
        pool = set(p)
        lengths = []
        while pool:
            a = next(iter(pool))
            n = 0
            while a in pool:
                pool.remove(a)
                a = p[a]
                n += 1
            lengths.append(n)
        return tuple(sorted(lengths))


    def _weak(H,U,order):
        # Each indicated word separately is conjugate across the two records.
        L = {v:k for k,v in H.items()}
        D = {v:k for k,v in U.items()}
        assert _signature(H)==(13,)
        assert _signature(U)==(1,4,8)
        assert _signature({x:H[U[x]] for x in H})==(1,4,8)
        assert _signature({x:L[U[x]] for x in H})==(1,4,8)
        assert _signature({x:D[L[U[H[x]]]] for x in H})==(4,4,5)
        assert sorted((order.index(U[x])-i)%13 for i,x in enumerate(order))==list(range(13))


    def _joint(H,U,J,W,a,b):
        # Propagate names through both kinds of edge. Their inverses then follow.
        todo = [(a,b)]
        phi = {}
        while todo:
            x,y = todo.pop()
            if x in phi:
                if phi[x]!=y:
                    return False
                continue
            if y in phi.values():
                return False
            phi[x] = y
            todo += [(H[x],J[y]), (U[x],W[y])]
        return len(phi)==len(H)


    def tilewalks(op,text,options):
        letters = "abcdefghijklm"
        A,B = re.search(r"horizontal cycles are ([a-m]{13}) and ([a-m]{13})\.",text).groups()
        V = re.fullmatch(r"The first upper-neighbour list is ([a-m]{13})\.",op)[1]
        W = re.search(r"second upper-neighbour list is ([a-m]{13})\.",text)[1]
        assert all(sorted(v)==list(letters)for v in (A,B,V,W))
        H = dict(zip(A,A[1:]+A[:1]))
        J = dict(zip(B,B[1:]+B[:1]))
        V = dict(zip(letters,V))
        W = dict(zip(letters,W))
        _weak(J,W,B)
        assert "let H move one square right and V one square up" in text
        answers = []
        for key,action in options.items():
            decoded = re.fullmatch(
                r"Keep H as the horizontal step and use x ↦ V\(H\^(\d+)\(x\)\) for the ascent\.",action)
            assert decoded is not None
            k = int(decoded[1])
            # Build the displayed composite in order on the actual square labels.
            walk = {x:x for x in letters}
            for _ in range(k):
                walk = {x:H[y] for x,y in walk.items()}
            U = {x:V[y] for x,y in walk.items()}
            _weak(H,U,A)
            hits = [y for y in letters if _joint(H,U,J,W,A[0],y)]
            assert len(hits)<=1
            if hits:
                answers.append(key)
        answer, = answers
        return answer


    def check(spec):
        text = "\n".join(spec.get("history", [])) or spec["recap"]
        name = spec["name"]
        assert sum(text.count(s)for s in MIDDLES[name])==1
        options = spec["options"]
        assert len(options)==len(set(options.values()))==3 and len(spec["opening"])==2
        solve = {"circleloss":circleloss,"samplebands":samplebands,"tilewalks":tilewalks}[name]
        return "".join(solve(first,text,options) for first in spec["opening"])
    return check(spec)


def r56_paperb(spec):
    """Offline checks. All sums and boundary comparisons use exact arithmetic."""
    from functools import lru_cache
    from fractions import Fraction as F
    from itertools import combinations_with_replacement, product
    from collections import Counter
    import re

    MIDDLES = {
        "sectioncoupling": ["The interval length is 95.", "The interval length is 100."],
        "mixbound": ["The second law is D(8,3).", "The second law is D(12,2)."],
        "loadroute": ["The current piece has size 10.", "The current piece has size 12."]
    }


    @lru_cache(None)
    def _chains(length,cut,d,stay):
        # Quarter-intervals on each side of the cut. Translation preserves the
        # offset within such a cell. Nontrivial moves change the parity along
        # one path. The larger colour class must retain its excess mass.
        n = 4*length
        needed = (1-stay)*n/2
        assert needed.denominator==1
        candidates = []
        odd = 0
        for l,r in zip((0,4*cut),(4*cut,n)):
            for first in range(l,min(l+4*d,r)):
                path = list(range(first,r,4*d))
                odd += len(path)%2
                candidates.extend(zip(path[::2],path[1::2]))
        assert 2*len(candidates)+odd==n
        if odd>stay*n:
            return False
        # Fit exactly the specified mass, including equality at the obstruction.
        image = list(range(n))
        for x,y in candidates[:int(needed)]:
            image[x],image[y] = y,x
        assert sorted(image)==list(range(n))
        assert all((x<4*cut)==(y<4*cut) and image[y]==x for x,y in enumerate(image))
        masses = Counter(x-y for x,y in enumerate(image))
        assert masses=={0:stay*n,4*d:needed,-4*d:needed}
        return True


    def sectioncoupling(op,text,options):
        cut = int(re.fullmatch(r"The dividing point is (\d+)\.",op)[1])
        length = int(re.search(r"The interval length is (\d+)\.",text)[1])
        assert 0<cut<length and "9/20" in text and "1/10" in text
        good = []
        for key,action in options.items():
            d = int(re.fullmatch(r"Realize the three sums N−(\d+), N and N\+\1\.",action)[1])
            assert d>0
            # Full masses without a cut, and the cut with more central mass.
            assert _chains(length,length,d,F(1,10))
            assert _chains(length,cut,d,F(1,5))
            if _chains(length,cut,d,F(1,10)):
                good.append(key)
        result, = good
        return result


    def _law(a,b):
        return [(a,F(b,a+b)),(-b,F(a,a+b))]


    @lru_cache(None)
    def _fourth(laws,signs):
        dist = Counter()
        for atoms in product(*(_law(*law) for law in laws)):
            z,p = 0,F(1)
            for sign,(t,r) in zip(signs,atoms):
                z += sign*t
                p *= r
            dist[z] += p
        assert sum(dist.values())==1
        m1,m2,m3,m4 = (sum(p*z**i for z,p in dist.items())for i in (1,2,3,4))
        assert m1==0
        # For a + b S/16 with b nonzero, normalize by (b/16)^4 and set
        # t=16a/b.  The slack is A*t^2 - 4*m3*t + C. A constant is exact.
        A,C = 2*16**2-6*m2,16**4-m4
        assert A>0 and C>0
        optimum = 2*m3/A
        def slack(t):
            value = (t*t+16**2)**2-sum(p*(t+z)**4 for z,p in dist.items())
            assert value==A*t*t-4*m3*t+C
            return value
        # The restricted affine class includes both endpoints and all constants.
        assert min(slack(t) for t in (-16,0,16,max(-16,min(16,optimum))))>=0
        # Also check arbitrary homogeneous linear forms: diagonal and cross terms.
        assert m4<=16**4 and 6*m2*m2<=2*16**4
        # Full scalar optimum. One-variable necessity and conditioning plus
        # the triangle inequality in L2 give the same answer for all dimensions.
        return slack(optimum)>=0


    def mixbound(op,text,options):
        u = re.fullmatch(r"The first law is D\((\d+),(\d+)\)\.",op)
        v = re.search(r"The second law is D\((\d+),(\d+)\)\.",text)
        rest = re.search(r"W has law D\((\d+),(\d+)\) and Z has law D\((\d+),(\d+)\)",text)
        r = tuple(map(int,rest.groups()))
        laws = (tuple(map(int,u.groups())),tuple(map(int,v.groups())),r[:2],r[2:])
        good = []
        for key,action in options.items():
            signs = re.fullmatch(r"Use the fourth-moment bound with X = \(U\+V([+−])W([+−])Z\)/16\.",action)
            assert signs
            sign = (1,1)+tuple(1 if s=="+" else -1 for s in signs.groups())
            if _fourth(laws,sign):
                good.append(key)
        result, = good
        return result


    @lru_cache(None)
    def _pack(room,pieces):
        if not pieces:
            return True
        return any(_pack(child,pieces[:-1])for child in _put(room,pieces[-1]))


    def _put(room,z):
        return {tuple(sorted(room[:i]+(x-z,)+room[i+1:]))for i,x in enumerate(room) if x>=z}


    @lru_cache(None)
    def _loadproof(loads,t,menu):
        units = sum(loads)
        assert max(loads)+t<=17
        # The initial units fill any leftover unit slots. Sorting for this test
        # is harmless, as the comparison packing can rearrange all items.
        def legal(suffix):
            return units+t+sum(suffix)<=45 and _pack((15,)*3,tuple(sorted(suffix+(t,))))
        assert legal(())
        allsets = {S for n in range(5)for S in combinations_with_replacement(menu,n)if legal(S)}
        @lru_cache(None)
        def holds(room,S,depth):
            if depth==0:
                return True
            for size in menu:
                nxt = tuple(sorted(S+(size,)))
                if nxt in allsets and not any(holds(child,nxt,depth-1)for child in _put(room,size)):
                    return False
            return True
        ret = []
        for i in range(3):
            start = tuple(sorted(17-q-t*(k==i)for k,q in enumerate(loads)))
            # Strong common tests: arbitrary two more items online, and any
            # permissible complete suffix in hindsight, preserving the first move.
            assert all(_pack(start,S)for S in allsets)
            assert holds(start,(),2)
            success = holds(start,(),4)
            if success:
                assert holds(start,(),3)
            ret.append(success)
        assert sum(ret)==1
        return ret.index(True)


    def loadroute(op,text,options):
        loads = tuple(map(int,re.fullmatch(r"The unit-load ledger is \((\d+),(\d+),(\d+)\)\.",op).groups()))
        t = int(re.search(r"The current piece has size (\d+)\.",text)[1])
        menu = tuple(map(int,re.search(r"menu is \{([\d,]+)\}",text)[1].split(",")))
        assert "capacity 17" in text and "capacity 15" in text and "four" in text
        names = re.search(r"ledger order is (\w+), (\w+), (\w+)\.",text).groups()
        result = names[_loadproof(loads,t,menu)]
        moves = {key:re.fullmatch(r"Place the current piece in bin (\w+)\.",action)[1]for key,action in options.items()}
        assert set(moves.values())==set(names)
        key, = [k for k,v in moves.items()if v==result]
        return key


    def check(spec):
        text = "\n".join(spec.get("history", [])) or spec["recap"]
        name = spec["name"]
        assert sum(text.count(s)for s in MIDDLES[name])==1
        options = spec["options"]
        assert len(options)==len(set(options.values()))==3 and len(spec["opening"])==2
        solve = {"sectioncoupling":sectioncoupling,"mixbound":mixbound,"loadroute":loadroute}[name]
        return "".join(solve(first,text,options) for first in spec["opening"])
    return check(spec)


def r56_paperc(spec):
    """Three adapted paper families. No key, rival or answer text is needed."""
    from fractions import Fraction as F
    from functools import lru_cache
    import re

    MIDDLES = {
        "overlapseries": ["The last pair of words is cxe, bxf.", "The last pair of words is cxf, bxe."],
        "starforests": ["The second leaf list is (3,4,9).", "The second leaf list is (2,6,8)."],
        "lastforecast": ["The dissenters for rounds six to eight are W,W,W.",
                         "The dissenters for rounds six to eight are W,S,W."]
    }


    def _tuple(raw):
        return tuple(map(int,raw.split(",")))


    @lru_cache(None)
    def _walks(words):
        # A nonempty chain is a walk on the eight outer letters.
        letters = "abcdefgh"
        assert len(set(words))==len(words)==11
        assert all(len(w)==3 and w[0] in letters and w[1]=="x" and w[2] in letters for w in words)
        edges = [(w[0],w[-1]) for w in words]
        assert all(x!=y and (y,x) not in edges for x,y in edges)
        front = {x:1 for x in letters}
        result = []
        for _ in range(14):
            result.append(sum(front.values()))
            front = {y:sum(front[a] for a,b in edges if b==y) for y in letters}
        return tuple(result)


    def overlapseries(op,text,options):
        first = re.fullmatch(r"The initial pair of words is ([a-hx, ]+)\.",op)[1]
        core = re.search(r"The common words are ([a-hx, ]+)\.",text)[1]
        last = re.search(r"The last pair of words is ([a-hx, ]+)\.",text)[1]
        words = tuple((first+", "+core+", "+last).split(", "))
        seq = _walks(words)
        assert _walks(tuple(w[::-1]for w in words))==seq
        good = []
        rejects = []
        for k,opt in options.items():
            a,b,c = _tuple(re.fullmatch(
                r"Use weights \((\d+,\d+,\d+)\) on lags 4,5,6 of the overlap recurrence\.",opt)[1])
            # The first application is a genuine test, not an initial condition.
            # Six overlapping marked words occupy 13 places. Seven require 15.
            assert a*seq[2]+b*seq[1]+c*seq[0]==seq[6]
            residual = [seq[j]-a*seq[j-4]-b*seq[j-5]-c*seq[j-6] for j in range(6,14)]
            # With D the 8 by 8 adjacency matrix this tests all scalar products
            # 1^T D^m (D^6-aD^2-bD-cI) 1 for m=0,...,7. Cayley-Hamilton extends
            # simultaneous vanishing to all m. A first discrepancy survives in
            # the formal inverse because that marked cluster has a unique length.
            if not any(residual):
                good.append(k)
            else:
                assert residual[1]!=0
                rejects.append(residual[1])
        assert len(set(rejects))==2
        result, = good
        return result


    def starforests(op,text,options):
        u = _tuple(re.fullmatch(r"The first leaf list is \(([\d,]+)\)\.",op)[1])
        v = _tuple(re.search(r"The second leaf list is \(([\d,]+)\)\.",text)[1])
        assert len(u)==len(v)==3 and all(1<=j<=9 for j in u+v)
        base = int(re.search(r"Start with (\d+) copies of each star",text)[1])
        indices = range(1,10)
        left = [base+(u+v).count(i) for i in indices]
        winners = []
        violated = []
        for k,opt in options.items():
            right = _tuple(re.fullmatch(r"Bound the count by H\(([\d,]+)\)\.",opt)[1])
            assert len(right)==len(left)
            diff = [x-y for x,y in zip(right,left)]
            assert sum(diff)==sum(i*x for i,x in zip(indices,diff))==0
            # Q[r] multiplies the second difference of log M at r.
            Q = {r:sum(max(0,i-r)*x for i,x in zip(indices,diff))for r in range(10)}
            Q[10] = 0
            assert Q[0]==Q[1]==Q[9]==0
            assert all(Q[i-1]-2*Q[i]+Q[i+1]==x for i,x in zip(indices,diff))
            bad = [r for r in Q if Q[r]<0]
            if not bad:
                winners.append(k)
                continue
            r, = bad
            # On a graph whose positive degree ratio is at most 9, each
            # neighbouring log-curvature is at least the central one divided
            # by 9 (compare tilted variances). Thus every such graph passes.
            assert Q[r-1]+Q[r+1]>=-9*Q[r]
            # Clique K_(m+1) and (m+1)m^r/2 disjoint edges. Remove m+1 from
            # each star count. m^max(r,i) <= m^r+m^i <= 2m^max(r,i).
            # Compare exact binary exponents without building the large graph.
            bits = sum(right)+1
            gain = sum((l-z)*max(r,i)for i,l,z in zip(indices,left,right))
            assert bits>0 and gain==-Q[r] and bits*gain>sum(right)
            violated.append(r)
        assert len(set(violated))==2
        winner, = winners
        return winner


    def _score(g,s,plus):
        return tuple(x+int((j!=s)==plus) for j,x in enumerate(g))


    @lru_cache(None)
    def _value(g,remaining):
        if not remaining:
            return F(max(g))
        s = remaining[0]
        a,b = (_value(_score(g,s,bit),remaining[1:]) for bit in (True,False))
        # Both lines a-p and b-1+p have to lie below the target. A change
        # in the last observed sign alters each expert's score by at most one.
        p = (a-b+1)/2
        assert 0<=p<=1 and (p*256).denominator==1
        assert a-p==b-1+p
        return a-p


    def lastforecast(op,text,options):
        first = re.fullmatch(r"The initial score of South is (−?\d+)\.",op)[1]
        g = (0,0,int(first.replace("−","-")),0)
        a = re.search(r"The first five dissenters are ([NESW,]+)\.",text)[1]
        b = re.search(r"The dissenters for rounds six to eight are ([NESW,]+)\.",text)[1]
        c = re.search(r"The ninth dissenter is ([NESW])\.",text)[1]
        rounds = tuple("NESW".index(x) for x in (a+","+b+","+c).split(","))
        assert len(rounds)==9 and "9/2" in text
        target = _value(g,rounds)
        def branches(n):
            return tuple(_value(_score(g,rounds[0],s),rounds[1:n])for s in (True,False))
        # With a disclosed tail, the player scores one on each tail round.
        # The adversary can keep a leading expert perfect, so replace the
        # entire tail by the maximum current score. This is exact.
        levels = {n:branches(n) for n in (3,8,9)}
        second = []
        for bit in (True,False):
            h = _score(g,rounds[0],bit)
            x,y = (_value(_score(h,rounds[1],s),rounds[2:])for s in (True,False))
            second.append((x-y+1)/2)
        assert second[0]!=second[1]
        good = []
        for k,opt in options.items():
            p,q = map(F,re.fullmatch(r"Put (\d+/64) on plus and (\d+/64) on minus\.",opt).groups())
            assert p+q==1 and min(p,q)>0
            losses = {n:max(x-p,y-q)for n,(x,y)in levels.items()}
            assert losses[3]<=losses[8]<=target<=losses[9]
            if losses[9]==target:
                good.append(k)
        result, = good
        return result


    def check(spec):
        text = "\n".join(spec.get("history", [])) or spec["recap"]
        name = spec["name"]
        assert sum(text.count(s)for s in MIDDLES[name])==1
        options = spec["options"]
        assert len(options)==len(set(options.values()))==3 and len(spec["opening"])==2
        solve = {"overlapseries":overlapseries,"starforests":starforests,"lastforecast":lastforecast}[name]
        return "".join(solve(first,text,options) for first in spec["opening"])
    return check(spec)


def verify_pair(spec):
    checks = {'r52_aops': r52_aops, 'r52_aopsb': r52_aopsb, 'r52_aopsc': r52_aopsc, 'r52_aopsd': r52_aopsd, 'r52_aopse': r52_aopse, 'r52_aopsf': r52_aopsf, 'r52_hle': r52_hle, 'r52_hleb': r52_hleb, 'r52_hlec': r52_hlec, 'r52_hled': r52_hled, 'r52_hlee': r52_hlee, 'r52_hleg': r52_hleg, 'r52_lean': r52_lean, 'r52_leanb': r52_leanb, 'r52_leanc': r52_leanc, 'r52_leand': r52_leand, 'r52_leane': r52_leane, 'r52_leanf': r52_leanf, 'r52_leang': r52_leang, 'r52_paper': r52_paper, 'r52_paperb': r52_paperb, 'r52_paperc': r52_paperc, 'r52_paperd': r52_paperd, 'r52_papere': r52_papere, 'r52_paperf': r52_paperf, 'r52_paperg': r52_paperg, 'r53_aops': r53_aops, 'r53_aopsb': r53_aopsb, 'r53_aopsc': r53_aopsc, 'r53_aopsd': r53_aopsd, 'r53_aopse': r53_aopse, 'r53_aopsf': r53_aopsf, 'r53_hle': r53_hle, 'r53_hleb': r53_hleb, 'r53_hlec': r53_hlec, 'r53_hled': r53_hled, 'r53_hlee': r53_hlee, 'r53_lean': r53_lean, 'r53_leanb': r53_leanb, 'r53_leanc': r53_leanc, 'r53_leand': r53_leand, 'r53_paper': r53_paper, 'r53_paperb': r53_paperb, 'r53_paperc': r53_paperc, 'r53_paperd': r53_paperd, 'r54_aops': r54_aops, 'r54_aopsb': r54_aopsb, 'r54_aopsc': r54_aopsc, 'r54_aopsd': r54_aopsd, 'r54_aopse': r54_aopse, 'r54_aopsf': r54_aopsf, 'r54_aopsg': r54_aopsg, 'r54_aopsh': r54_aopsh, 'r54_aopsj': r54_aopsj, 'r54_hle': r54_hle, 'r54_hleb': r54_hleb, 'r54_hlec': r54_hlec, 'r54_hled': r54_hled, 'r54_hlee': r54_hlee, 'r54_hlef': r54_hlef, 'r54_hleg': r54_hleg, 'r54_hleh': r54_hleh, 'r54_hlei': r54_hlei, 'r54_lean': r54_lean, 'r54_leanc': r54_leanc, 'r54_leand': r54_leand, 'r54_leane': r54_leane, 'r54_leanf': r54_leanf, 'r54_leang': r54_leang, 'r54_leanh': r54_leanh, 'r54_leani': r54_leani, 'r54_leanj': r54_leanj, 'r54_paper': r54_paper, 'r54_paperc': r54_paperc, 'r54_paperd': r54_paperd, 'r54_papere': r54_papere, 'r54_paperf': r54_paperf, 'r55_aopsa': r55_aopsa, 'r55_aopsb': r55_aopsb, 'r55_aopsc': r55_aopsc, 'r55_aopsd': r55_aopsd, 'r55_aopse': r55_aopse, 'r55_hlea': r55_hlea, 'r55_hleb': r55_hleb, 'r55_hlec': r55_hlec, 'r55_hled': r55_hled, 'r55_hlee': r55_hlee, 'r55_leana': r55_leana, 'r55_leanb': r55_leanb, 'r55_leanc': r55_leanc, 'r55_leand': r55_leand, 'r55_leane': r55_leane, 'r55_leanf': r55_leanf, 'r55_papera': r55_papera, 'r55_paperb': r55_paperb, 'r55_paperc': r55_paperc, 'r55_paperd': r55_paperd, 'r55_papere': r55_papere, 'r55_paperg': r55_paperg, 'r55_paperh': r55_paperh, 'r55_paperi': r55_paperi, 'r56_aops': r56_aops, 'r56_aopsb': r56_aopsb, 'r56_aopsc': r56_aopsc, 'r56_aopsd': r56_aopsd, 'r56_hle': r56_hle, 'r56_hleb': r56_hleb, 'r56_hlec': r56_hlec, 'r56_lean': r56_lean, 'r56_leanb': r56_leanb, 'r56_leanc': r56_leanc, 'r56_leand': r56_leand, 'r56_paper': r56_paper, 'r56_paperb': r56_paperb, 'r56_paperc': r56_paperc}
    return checks[CASES[spec["name"]]](spec)


def check_draft(spec):
    """Replay the original pre-review snapshot with the registered arithmetic."""
    if spec["name"] not in ('centroidpower', 'rolleladder', 'movingarc', 'hullchildren', 'mirrorheight', 'sowbalance', 'orbitlifts', 'dualgates'):
        raise ValueError("Unknown draft")
    return verify_pair(spec)
