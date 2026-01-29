from dataclasses import dataclass
from typing import Optional, Literal

from rich import print
from rich.prompt import Prompt, IntPrompt, Confirm


Platform = Literal["ticketnew", "bookmyshow", "auto"]


@dataclass
class BookingRequest:
    platform: Platform
    city: str
    venue: Optional[str]
    movie_or_event: str
    date: str  # free-form for now, e.g. "2026-01-30" or "Friday evening"
    show_time: str
    tickets_count: int
    seat_preference: Optional[str]
    user_name: Optional[str] = None


class BaseProvider:
    name: str

    def book(self, request: BookingRequest) -> None:
        raise NotImplementedError


class TicketNewProvider(BaseProvider):
    name = "TicketNew"

    def book(self, request: BookingRequest) -> None:
        """
        TODO: Implement real automation for TicketNew here.

        Suggested steps (with Selenium/Playwright):
        - Open TicketNew.
        - Select city and search for movie/event.
        - Choose theatre and show time.
        - Select number of seats and preferred section.
        - Proceed to payment page.
        """
        print(f"[bold cyan]Simulating booking on {self.name}[/bold cyan]")
        print(request)
        print(
            "[yellow]Implement browser automation here to complete the booking on TicketNew.[/yellow]"
        )


class BookMyShowProvider(BaseProvider):
    name = "BookMyShow"

    def book(self, request: BookingRequest) -> None:
        """
        TODO: Implement real automation for BookMyShow here.

        Suggested steps (with Selenium/Playwright):
        - Open BookMyShow.
        - Select city and search for movie/event.
        - Pick cinema, date, and show time.
        - Choose ticket count and seats/section.
        - Proceed to payment page.
        """
        print(f"[bold cyan]Simulating booking on {self.name}[/bold cyan]")
        print(request)
        print(
            "[yellow]Implement browser automation here to complete the booking on BookMyShow.[/yellow]"
        )


def choose_platform() -> Platform:
    print("[bold green]Which platform do you want to use?[/bold green]")
    print("1) TicketNew")
    print("2) BookMyShow")
    print("3) Let agent decide (auto)")

    while True:
        choice = Prompt.ask("Enter choice", choices=["1", "2", "3"], default="3")
        if choice == "1":
            return "ticketnew"
        if choice == "2":
            return "bookmyshow"
        if choice == "3":
            return "auto"


def collect_booking_preferences() -> BookingRequest:
    print("[bold magenta]Let's collect your booking details.[/bold magenta]")

    platform = choose_platform()
    city = Prompt.ask("City", default="Bengaluru")
    venue = Prompt.ask(
        "Preferred theatre/venue (optional, press Enter to skip)", default=""
    ).strip() or None

    movie_or_event = Prompt.ask("Movie or event name")
    date = Prompt.ask("Date (e.g. 2026-01-30 or 'Friday evening')")
    show_time = Prompt.ask("Show time (e.g. 7:30 PM)")

    tickets_count = IntPrompt.ask("How many tickets?", default=2)
    seat_preference = Prompt.ask(
        "Seat preference (e.g. front/middle/back or gold/silver) – optional",
        default="",
    ).strip() or None

    user_name = Prompt.ask("Name to keep on booking (optional)", default="").strip() or None

    return BookingRequest(
        platform=platform,
        city=city,
        venue=venue,
        movie_or_event=movie_or_event,
        date=date,
        show_time=show_time,
        tickets_count=tickets_count,
        seat_preference=seat_preference,
        user_name=user_name,
    )


def choose_provider(request: BookingRequest) -> BaseProvider:
    if request.platform == "ticketnew":
        return TicketNewProvider()
    if request.platform == "bookmyshow":
        return BookMyShowProvider()

    # Simple auto strategy: choose by keyword in venue or movie/event,
    # you can replace this with a smarter preference or config.
    venue_or_title = (request.venue or "") + " " + request.movie_or_event.lower()
    if "imax" in venue_or_title or "bms" in venue_or_title:
        return BookMyShowProvider()
    return TicketNewProvider()


def main() -> None:
    print("[bold blue]AI Ticket Booking Agent (CLI scaffold)[/bold blue]")

    request = collect_booking_preferences()

    print("\n[bold green]Summary of your request:[/bold green]")
    print(f"- Platform preference: {request.platform}")
    print(f"- City: {request.city}")
    print(f"- Venue: {request.venue or 'No specific venue'}")
    print(f"- Movie/Event: {request.movie_or_event}")
    print(f"- Date: {request.date}")
    print(f"- Show time: {request.show_time}")
    print(f"- Tickets: {request.tickets_count}")
    print(f"- Seat preference: {request.seat_preference or 'No specific preference'}")
    print(f"- Name: {request.user_name or 'Not specified'}")

    if not Confirm.ask("Proceed with this booking request?", default=True):
        print("[red]Booking cancelled by user.[/red]")
        return

    provider = choose_provider(request)
    print(f"\n[bold green]Using provider:[/bold green] {provider.name}")

    provider.book(request)
    print("\n[bold yellow]NOTE:[/bold yellow] This is a simulation. Implement real browser automation in the provider classes.")


if __name__ == "__main__":
    main()

