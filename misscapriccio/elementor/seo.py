# SEO por página: (nombre, slug, keyword, metatítulo, metadescripción)
# Regla: metatítulo (<=60) y metadescripción (120-160) EMPIEZAN por la keyword.
SEO = {
 '01-inicio': ('Inicio', '/', 'MissCapriccio', 'MissCapriccio | Eventos, asistencia privada y marcas de lujo',
   'MissCapriccio conecta marcas, empresas, talento y oportunidades del mundo del lujo: eventos, asistencia personal, representación de marcas, Journal y Studio.'),
 '02-misscapriccio': ('MissCapriccio', 'misscapriccio', 'experiencias de lujo a medida', 'Experiencias de lujo a medida | MissCapriccio',
   'Experiencias de lujo a medida: eventos exclusivos, asistencia personal privada y representación de marcas, gestionados con discreción y atención al detalle.'),
 '03-eventos': ('Organización de Eventos', 'eventos', 'organización de eventos de lujo', 'Organización de eventos de lujo | MissCapriccio',
   'Organización de eventos de lujo a medida: corporativos, privados y activaciones de marca, con espacios exclusivos, gastronomía y coordinación integral.'),
 '04-personal-assistance': ('Personal Assistance', 'concierge', 'asistente personal privado', 'Asistente personal privado y concierge | MissCapriccio',
   'Asistente personal privado para reservas exclusivas, agenda, viajes y experiencias a medida. Gestionamos con discreción todo lo que necesitas.'),
 '05-luxury-brand-manager': ('Luxury Brand Manager', 'marcas', 'representación de marcas de lujo', 'Representación de marcas de lujo | MissCapriccio',
   'Representación de marcas de lujo emergentes: posicionamiento, imagen y desarrollo de negocio para entrar en nuevos mercados nacionales e internacionales.'),
 '06-capriccio-journal': ('Capriccio Journal', 'journal', 'noticias del sector del lujo', 'Noticias del sector del lujo | Capriccio Journal',
   'Noticias del sector del lujo con análisis estratégico: por qué deciden así las grandes marcas, hacia dónde va el mercado y qué podemos aprender de ello.'),
 '07-capriccio-business-partner': ('Capriccio Business Partner', 'business-partner', 'agente comercial externo', 'Agente comercial externo | Capriccio Business Partner',
   'Agente comercial externo para llegar a nuevos mercados sin abrir oficina: prospección, networking y seguimiento comercial como tu partner territorial.'),
 '08-capriccio-studio': ('Capriccio Studio', 'studio', 'modelos generados con IA', 'Modelos generados con IA y reales | Capriccio Studio',
   'Modelos generados con IA y modelos reales para campañas publicitarias: perfiles a medida, continuidad visual y costes flexibles según tu proyecto.'),
 '09-proyectos': ('Proyectos', 'proyectos', 'portfolio de eventos de lujo', 'Portfolio de eventos de lujo y marcas | MissCapriccio',
   'Portfolio de eventos de lujo, marcas representadas, campañas y colaboraciones: proyectos que demuestran cómo ejecutamos cada idea de principio a fin.'),
 '10-quien-es': ('Quién es MissCapriccio', 'carla', 'Carla Solà', 'Carla Solà | Fundadora de MissCapriccio',
   'Carla Solà, fundadora de MissCapriccio, aporta más de 17 años de experiencia en hospitalidad, gestión de proyectos y atención al cliente de alto nivel.'),
 '11-contacto': ('Contacto', 'contacto', 'contacto MissCapriccio', 'Contacto MissCapriccio | Eventos y marcas de lujo',
   'Contacto MissCapriccio: cuéntanos tu proyecto de evento, representación de marca, expansión comercial, campaña o asistencia personal privada.'),
}
if __name__ == '__main__':
    for k, (n, s, kw, t, d) in SEO.items():
        ok = len(t) <= 60 and 120 <= len(d) <= 160 and t.lower().startswith(kw.lower()) and d.lower().startswith(kw.lower())
        print(k.ljust(32), len(t), len(d), 'OK' if ok else '<<< REVISAR')
