# SEO por página: (nombre, slug, keyword, metatítulo, metadescripción)
SEO = {
 '01-inicio': ('Inicio', '/', 'ecosistema del lujo', 'MissCapriccio | Ecosistema del lujo, estrategia y conexiones',
   'Plataforma que conecta marcas, empresas, talento y oportunidades en el mercado del lujo: eventos, asistencia privada, representación, Journal y Studio.'),
 '02-misscapriccio': ('MissCapriccio', 'misscapriccio', 'eventos y asistencia de lujo', 'MissCapriccio | Eventos, asistencia privada y marcas de lujo',
   'Creamos experiencias y representamos marcas: eventos a medida, asistencia personal privada y representación de marcas de lujo emergentes, con discreción.'),
 '03-eventos': ('Organización de Eventos', 'eventos', 'organización de eventos de lujo', 'Organización de eventos de lujo a medida | MissCapriccio',
   'Diseñamos eventos corporativos y privados que se recuerdan: espacios exclusivos, gastronomía, ambientación y coordinación integral de principio a fin.'),
 '04-personal-assistance': ('Personal Assistance', 'concierge', 'asistencia personal privada', 'Asistencia personal privada y concierge | MissCapriccio',
   'Reservas exclusivas, agenda, viajes y experiencias privadas gestionados con discreción y eficacia. Convertimos lo complejo en sencillo.'),
 '05-luxury-brand-manager': ('Luxury Brand Manager', 'marcas', 'representación de marcas de lujo', 'Representación de marcas de lujo emergentes | MissCapriccio',
   'Puente estratégico entre marcas de lujo y nuevos mercados: posicionamiento, imagen, desarrollo de negocio y gestión operativa nacional e internacional.'),
 '06-capriccio-journal': ('Capriccio Journal', 'journal', 'noticias del mercado del lujo', 'Capriccio Journal | Análisis del mercado del lujo',
   'The Luxury Market Journal: noticias y análisis estratégico del mercado del lujo. Por qué deciden las grandes marcas y qué podemos aprender de ello.'),
 '07-capriccio-business-partner': ('Capriccio Business Partner', 'business-partner', 'representación comercial territorial', 'Representación comercial y expansión | Business Partner',
   'Lleva tu negocio a nuevos mercados sin abrir oficina: prospección, networking y representación comercial territorial como partner externo de expansión.'),
 '08-capriccio-studio': ('Capriccio Studio', 'studio', 'agencia de modelos con IA', 'Capriccio Studio | Agencia de modelos reales y con IA',
   'Hybrid Model Agency: modelos reales y embajadores digitales creados con inteligencia artificial para campañas publicitarias flexibles y a medida.'),
 '09-proyectos': ('Proyectos', 'proyectos', 'proyectos de eventos y marcas de lujo', 'Proyectos y portfolio de lujo | MissCapriccio',
   'Eventos, marcas representadas, campañas, modelos, colaboraciones y casos de éxito. MissCapriccio no solo comunica servicios: ejecuta proyectos.'),
 '10-quien-es': ('Quién es MissCapriccio', 'carla', 'Carla Solà MissCapriccio', 'Carla Solà, fundadora de MissCapriccio | Quién es',
   'Más de 17 años de experiencia en hospitalidad y gestión de proyectos. Conoce a Carla Solà y la mirada estratégica y detallista de MissCapriccio.'),
 '11-contacto': ('Contacto', 'contacto', 'contacto MissCapriccio', 'Contacto | MissCapriccio, eventos y marcas de lujo',
   'Cuéntanos tu proyecto: eventos, representación de marcas, expansión comercial, campañas o asistencia personal privada. Nos encargamos del resto.'),
}
if __name__ == '__main__':
    for k, (n, s, kw, t, d) in SEO.items():
        print(k.ljust(32), len(t), len(d), '' if len(t) <= 60 and 120 <= len(d) <= 160 else '<<< REVISAR', '' if kw.lower().split()[0] in (t + d).lower() else 'kw?')
