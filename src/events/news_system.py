"""
News-System für Pfandtycoon
Zeigt Nachrichten über Stadt-Ereignisse und relevante Entwicklungen
"""

import random
from datetime import datetime


class NewsSystem:
    """Generiert und verwaltet Nachrichten"""

    def __init__(self):
        self.news_archive = []
        self.daily_news = []

    def generate_daily_news(self, weather, events, player_stats):
        """Generiert tägliche Nachrichten"""
        news = []

        # Wetter-Nachrichten
        if random.random() < 0.3:
            news.append(self._generate_weather_news(weather))

        # Event-bezogene Nachrichten
        if events and random.random() < 0.5:
            news.append(self._generate_event_news(events))

        # Stadt-Nachrichten
        if random.random() < 0.4:
            news.append(self._generate_city_news())

        # Wirtschafts-Nachrichten
        if random.random() < 0.2:
            news.append(self._generate_economy_news())

        # Soziale Nachrichten
        if random.random() < 0.25:
            news.append(self._generate_social_news())

        # Spieler-relevante Nachrichten
        if random.random() < 0.15:
            news.append(self._generate_player_relevant_news(player_stats))

        self.daily_news = news
        self.news_archive.extend(news)

        return news

    def _generate_weather_news(self, weather):
        """Wetter-bezogene Nachrichten"""
        weather_news = {
            "sonnig": [
                "Meteorologen versprechen sonniges Wetter für die kommenden Tage!",
                "Sonne satt! Perfektes Wetter für Outdoor-Aktivitäten.",
                "Hitzerekord möglich - Stadt rechnet mit vollen Parks."
            ],
            "regnerisch": [
                "Regenwarnung: Bewohner sollten Regenschirme bereithalten.",
                "Nasses Wetter hält an - Stadt bereitet sich auf Überflutungen vor.",
                "Dauerregen macht Kölnern zu schaffen."
            ],
            "schneefall": [
                "Schneefall angekündigt - Winterdienste in Bereitschaft.",
                "Weiße Weihnacht? Schnee erwartet!",
                "Schnee-Chaos befürchtet - Stadt rüstet Räumdienste auf."
            ],
            "Sturm": [
                "Sturmwarnung! Bewohner sollen zu Hause bleiben.",
                "Orkan zieht auf - Stadt schließt Parks.",
                "Unwetter-Alarm: Starker Sturm erwartet."
            ]
        }

        current = weather.current_weather.value
        messages = weather_news.get(current, ["Wetter bleibt wechselhaft."])

        return {
            "category": "Wetter",
            "headline": random.choice(messages),
            "relevance": "medium"
        }

    def _generate_event_news(self, events):
        """Event-bezogene Nachrichten"""
        event = random.choice(events)

        headlines = [
            f"Großveranstaltung angekündigt: {event.get('title', 'Event')}!",
            f"Stadt bereitet sich auf {event.get('title', 'Event')} vor",
            f"{event.get('title', 'Event')} lockt tausende Besucher"
        ]

        return {
            "category": "Events",
            "headline": random.choice(headlines),
            "relevance": "high"
        }

    def _generate_city_news(self):
        """Allgemeine Stadt-Nachrichten"""
        news = [
            # Infrastruktur
            {
                "category": "Infrastruktur",
                "headline": "Stadt plant mehr Mülleimer in Grünanlagen",
                "relevance": "low"
            },
            {
                "category": "Infrastruktur",
                "headline": "Neue Recycling-Stationen in Planung",
                "relevance": "medium"
            },
            {
                "category": "Infrastruktur",
                "headline": "Pfandsystem wird erweitert - Mehr Pfand auf Dosen",
                "relevance": "high"
            },
            # Verkehr
            {
                "category": "Verkehr",
                "headline": "Streik bei der KVB - Öffentlicher Verkehr eingeschränkt",
                "relevance": "medium"
            },
            {
                "category": "Verkehr",
                "headline": "Neue Fahrradwege in der Innenstadt",
                "relevance": "low"
            },
            # Kultur
            {
                "category": "Kultur",
                "headline": "Neues Museum öffnet nächsten Monat",
                "relevance": "low"
            },
            {
                "category": "Kultur",
                "headline": "Philharmonie plant Konzertreihe",
                "relevance": "low"
            },
            # Sport
            {
                "category": "Sport",
                "headline": "1. FC Köln verpflichtet neuen Stürmer",
                "relevance": "low"
            },
            {
                "category": "Sport",
                "headline": "Köln-Marathon bricht Teilnehmer-Rekord",
                "relevance": "medium"
            },
            # Sicherheit
            {
                "category": "Sicherheit",
                "headline": "Polizei verstärkt Kontrollen in der Innenstadt",
                "relevance": "high"
            },
            {
                "category": "Sicherheit",
                "headline": "Einbruchsserie hält Veedel in Atem",
                "relevance": "medium"
            }
        ]

        return random.choice(news)

    def _generate_economy_news(self):
        """Wirtschafts-Nachrichten"""
        news = [
            {
                "category": "Wirtschaft",
                "headline": "Einzelhandel klagt über Umsatzrückgang",
                "relevance": "low"
            },
            {
                "category": "Wirtschaft",
                "headline": "Pfandpreise könnten bald steigen",
                "relevance": "high"
            },
            {
                "category": "Wirtschaft",
                "headline": "Getränkehersteller erhöhen Preise",
                "relevance": "medium"
            },
            {
                "category": "Wirtschaft",
                "headline": "Supermarkt-Ketten führen neue Pfandautomaten ein",
                "relevance": "high"
            },
            {
                "category": "Wirtschaft",
                "headline": "Arbeitslosenquote sinkt leicht",
                "relevance": "low"
            },
            {
                "category": "Wirtschaft",
                "headline": "Mindestlohn soll erhöht werden",
                "relevance": "medium"
            }
        ]

        return random.choice(news)

    def _generate_social_news(self):
        """Soziale Nachrichten"""
        news = [
            {
                "category": "Soziales",
                "headline": "Neue Obdachlosenunterkunft öffnet in Ehrenfeld",
                "relevance": "high"
            },
            {
                "category": "Soziales",
                "headline": "Tafel sucht dringend Spenden",
                "relevance": "medium"
            },
            {
                "category": "Soziales",
                "headline": "Stadt plant mehr Sozialwohnungen",
                "relevance": "medium"
            },
            {
                "category": "Soziales",
                "headline": "Hilfsorganisation startet Winterhilfe",
                "relevance": "high"
            },
            {
                "category": "Soziales",
                "headline": "Bürgerinitiative fordert mehr Unterstützung für Bedürftige",
                "relevance": "medium"
            },
            {
                "category": "Soziales",
                "headline": "Suppenküche erweitert Öffnungszeiten",
                "relevance": "high"
            },
            {
                "category": "Soziales",
                "headline": "Spendenaktion für Obdachlose erfolgreich",
                "relevance": "medium"
            }
        ]

        return random.choice(news)

    def _generate_player_relevant_news(self, player_stats):
        """Spieler-relevante Nachrichten"""
        news = []

        # Basierend auf Spieler-Situation
        if player_stats.get('money', 0) < 100:
            news.append({
                "category": "Hilfsangebote",
                "headline": "Sozialamt bietet Notfall-Hilfe für Bedürftige",
                "relevance": "high"
            })

        if player_stats.get('health', 100) < 50:
            news.append({
                "category": "Gesundheit",
                "headline": "Kostenlose Gesundheits-Checks für Obdachlose",
                "relevance": "high"
            })

        # Allgemeine relevante News
        news.extend([
            {
                "category": "Tipps",
                "headline": "Experte verrät: Die besten Zeiten zum Flaschensammeln",
                "relevance": "high"
            },
            {
                "category": "Tipps",
                "headline": "Wo findet man die meisten Pfandflaschen?",
                "relevance": "high"
            },
            {
                "category": "Community",
                "headline": "Flaschensammler organisieren sich - Gegenseitige Hilfe",
                "relevance": "medium"
            }
        ])

        return random.choice(news) if news else self._generate_city_news()

    def get_daily_news(self):
        """Gibt heutige Nachrichten zurück"""
        return self.daily_news

    def get_news_summary(self):
        """Gibt Nachrichten-Zusammenfassung zurück"""
        if not self.daily_news:
            return "Keine besonderen Nachrichten heute."

        summary = "📰 NACHRICHTEN DES TAGES 📰\n\n"

        for i, news in enumerate(self.daily_news, 1):
            relevance_icon = {
                "high": "🔴",
                "medium": "🟡",
                "low": "🟢"
            }.get(news.get('relevance', 'low'), "⚪")

            summary += f"{relevance_icon} [{news['category']}] {news['headline']}\n"

        return summary
