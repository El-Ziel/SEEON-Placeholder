# Meta titles/descriptions per page and language (SEO). Applied to the EN source and translations.
M = {
'home': {
 'en': ("SEEON | Professional Proximity Infrastructure", "SEEON makes professional proximity visible across events, business travel and hospitality. Privacy-first, opt-in and without location tracking."),
 'de': ("SEEON | Professional Proximity Infrastructure", "SEEON macht berufliche Nähe sichtbar: auf Veranstaltungen, auf Geschäftsreisen und in Hotels. Privacy-first, freiwillig und ohne Standort-Tracking."),
 'fr': ("SEEON | Professional Proximity Infrastructure", "SEEON rend visible la proximité professionnelle lors d'événements, de voyages d'affaires et à l'hôtel. Privacy-first, volontaire et sans suivi de localisation."),
 'es': ("SEEON | Professional Proximity Infrastructure", "SEEON hace visible la proximidad profesional en eventos, viajes de negocios y hoteles. Privacy-first, voluntario y sin rastreo de ubicación."),
 'pt': ("SEEON | Professional Proximity Infrastructure", "A SEEON torna visível a proximidade profissional em eventos, viagens de negócios e hotéis. Privacy-first, voluntária e sem rastreamento de localização."),
 'it': ("SEEON | Professional Proximity Infrastructure", "SEEON rende visibile la prossimità professionale durante eventi, viaggi d'affari e in hotel. Privacy-first, su base volontaria e senza tracciamento della posizione."),
},
'tradefairs': {
 'en': ("Trade Fair Networking | SEEON", "SEEON shows trade fair attendees who is relevant around them: in the hall, in nearby hotels and, if they choose, across the city. Opt-in, no tracking."),
 'de': ("Networking auf Messen | SEEON", "SEEON zeigt Messebesuchern, wer in ihrer Nähe relevant ist: in der Halle, in Hotels in der Nähe und, wenn sie wollen, in der ganzen Stadt. Freiwillig, kein Tracking."),
 'fr': ("Networking sur les salons | SEEON", "SEEON montre aux visiteurs d'un salon qui est pertinent autour d'eux : dans le hall, dans les hôtels proches et, s'ils le souhaitent, dans toute la ville. Sans suivi."),
 'es': ("Networking en ferias | SEEON", "SEEON muestra a los asistentes de una feria quién es relevante a su alrededor: en el pabellón, en hoteles cercanos y, si lo desean, en toda la ciudad. Sin rastreo."),
 'pt': ("Networking em feiras | SEEON", "A SEEON mostra aos visitantes de uma feira quem é relevante à sua volta: no pavilhão, nos hotéis próximos e, se quiserem, em toda a cidade. Sem rastreamento."),
 'it': ("Networking in fiera | SEEON", "SEEON mostra ai visitatori di una fiera chi è rilevante intorno a loro: nel padiglione, negli hotel vicini e, se lo desiderano, in tutta la città. Senza tracciamento."),
},
'businesstravel': {
 'en': ("Business Travel Networking for Companies and Associations | SEEON", "SEEON shows who is relevant around you on business trips: colleagues, partners and members. For companies and associations. Opt-in, no tracking."),
 'de': ("Networking auf Geschäftsreisen für Unternehmen und Verbände | SEEON", "SEEON zeigt auf Geschäftsreisen, wer in Ihrer Nähe relevant ist: Kollegen, Partner und Mitglieder. Für Unternehmen und Verbände. Freiwillig, kein Tracking."),
 'fr': ("Networking en voyage d'affaires pour entreprises et associations | SEEON", "SEEON montre qui est pertinent autour de vous en voyage d'affaires : collègues, partenaires et membres. Pour les entreprises et les associations. Sans suivi."),
 'es': ("Networking en viajes de negocios para empresas y asociaciones | SEEON", "SEEON muestra quién es relevante a su alrededor en viajes de negocios: colegas, socios y miembros. Para empresas y asociaciones. Voluntario, sin rastreo."),
 'pt': ("Networking em viagens de negócios para empresas e associações | SEEON", "A SEEON mostra quem é relevante à sua volta em viagens de negócios: colegas, parceiros e membros. Para empresas e associações. Sem rastreamento."),
 'it': ("Networking nei viaggi d'affari per aziende e associazioni | SEEON", "SEEON mostra chi è rilevante intorno a lei nei viaggi d'affari: colleghi, partner e membri. Per aziende e associazioni. Senza tracciamento."),
},
'traveljourney': {
 'en': ("Unplanned Business Encounters Along the Journey | SEEON", "From the airport lounge to the trade fair hall and the hotel bar: how SEEON makes relevant professionals nearby visible on a business trip. Opt-in, privacy-first."),
 'de': ("Ungeplante Geschäftsbegegnungen auf der Reise | SEEON", "Von der Flughafen-Lounge über die Messehalle bis zur Hotelbar: wie SEEON relevante Menschen in der Nähe auf Geschäftsreise sichtbar macht. Freiwillig, Privacy-first."),
 'fr': ("Rencontres d'affaires imprévues tout au long du voyage | SEEON", "Du salon de l'aéroport au hall du salon et au bar de l'hôtel : comment SEEON rend visibles les professionnels pertinents à proximité en voyage d'affaires."),
 'es': ("Encuentros de negocios imprevistos durante el viaje | SEEON", "De la sala VIP del aeropuerto al pabellón de la feria y al bar del hotel: cómo SEEON hace visibles a los profesionales relevantes cercanos en un viaje de negocios."),
 'pt': ("Encontros de negócios imprevistos ao longo da viagem | SEEON", "Da sala VIP do aeroporto ao pavilhão da feira e ao bar do hotel: como a SEEON torna visíveis os profissionais relevantes por perto numa viagem de negócios."),
 'it': ("Incontri d'affari imprevisti lungo il viaggio | SEEON", "Dalla lounge dell'aeroporto al padiglione della fiera fino al bar dell'hotel: come SEEON rende visibili i professionisti rilevanti vicini in viaggio d'affari."),
},
}
# Short page names for breadcrumbs
NAMES = {
 'tradefairs': {'en':'Trade fairs','de':'Messen','fr':'Salons','es':'Ferias','pt':'Feiras','it':'Fiere'},
 'businesstravel': {'en':'Business travel','de':'Geschäftsreisen','fr':"Voyages d'affaires",'es':'Viajes de negocios','pt':'Viagens de negócios','it':"Viaggi d'affari"},
 'traveljourney': {'en':'Travel journey','de':'Die Reise','fr':'Le voyage','es':'El viaje','pt':'A viagem','it':'Il viaggio'},
}
LINKEDIN_ELMAR = 'https://www.linkedin.com/in/elmar-zimmermann'
ORG_ID = 'https://seeon.io/#organization'
SITE_ID = 'https://seeon.io/#website'
PERSON_ID = 'https://seeon.io/#elmar-zimmermann'

def graph(lang, page, url, title, desc):
    import json
    home = 'https://seeon.io/' if lang == 'en' else f'https://seeon.io/{lang}/'
    org = {"@type":"Organization","@id":ORG_ID,"name":"SEEON","url":"https://seeon.io/","email":"hello@seeon.io",
           "image":"https://seeon.io/og-image.jpg","description":M['home']['en'][1],"founder":{"@id":PERSON_ID}}
    person = {"@type":"Person","@id":PERSON_ID,"name":"Elmar Zimmermann","sameAs":[LINKEDIN_ELMAR],"worksFor":{"@id":ORG_ID}}
    site = {"@type":"WebSite","@id":SITE_ID,"url":"https://seeon.io/","name":"SEEON","publisher":{"@id":ORG_ID},
            "inLanguage":["en","de","fr","es","pt","it"]}
    wp = {"@type":"WebPage","@id":url+"#webpage","url":url,"name":title,"description":desc,"inLanguage":lang,
          "isPartOf":{"@id":SITE_ID},"about":{"@id":ORG_ID},"publisher":{"@id":ORG_ID}}
    g = [org, person, site, wp]
    if page != 'home':
        bc = {"@type":"BreadcrumbList","@id":url+"#breadcrumb","itemListElement":[
              {"@type":"ListItem","position":1,"name":"SEEON","item":home},
              {"@type":"ListItem","position":2,"name":NAMES[page][lang],"item":url}]}
        wp["breadcrumb"] = {"@id":bc["@id"]}
        g.append(bc)
    return json.dumps({"@context":"https://schema.org","@graph":g}, ensure_ascii=False)
