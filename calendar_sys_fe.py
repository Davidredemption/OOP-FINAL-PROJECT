# Import the tkinter library to build the GUI
import tkinter as tk
# Import the calendar class from the tkcalendar to generate the interactive calendar grid
from tkcalendar import Calendar
# Import the datetime and date modules to handle, convert, and format data strings.
from datetime import datetime, date
# Import the data retrieval function from the local database communication module
from database import get_assignments_by_date

# define the CalendarPage class inheriting from tk.Frame to create a reusable layout container.
class CalendarPage(tk.Frame):
    # constructor method initialized when the calendar page frame is instantiated
    def __init__(self, parent):
        # call the parent class constructor and set the interface background color.
        super().__init__(parent, bg="white")
        # fetch the current local system date to establish a dynamic calendar starting viewpoint
        today = date.today()

        # ==================== CALENDAR WORKSPACE ====================
        # instantiate a dedicated tk.Frame component to group the calendar modules cleanly.
        calendar_container = tk.Frame(self, bg="white", padx=20, pady=20)
        # mount the container using pack geometry to expland both vertically and horizontally.
        calendar_container.pack(fill="both", expand=True)

        # Header Title
        # create a standard tk.Label component to display the primary heading text.
        module_title = tk.Label(
            calendar_container, # nest the label inside the calendar container frame
            text="Assignment Calendar System", # set the header display string literal
            font=("Times New Roman", 20, "bold"), # apply a professional typography style, size and weight
            bg="white", # match the local background surface color.
            fg="maroon" # set the text color to the institutional maroon identity accent.
        )
        # deploy the header to the screen,align to the west(left side), and apply bottom padding
        module_title.pack(anchor="w", pady=(0, 20))

        # Calendar Widget
        # initialize and configure the interactive calendar interface grid component
        self.cal = Calendar(
            calendar_container, # nest the widget directly inside the workspace container frame
            selectmode="day", # restrict selection behaviors to single specific calendar dates.
            year=today.year, # pass the current system year string as the baseline state.
            month=today.month, # pass the current system month index as the baseline state.
            day=today.day, # pass the current system calendar day as the default selection
            background="maroon", # set the primary header row coloration background.
            foreground="white", # set the text character color within the header block.
            headersbackground="maroon", # configure the day of week subheader background color.
            headersforeground="white", # configure the text indicator color for the day rows.
            weekendbackground="snow", # apply a distinct subtle contrast style for weekend cells.
            font=("Times New Roman", 12) # enforce clean text readability within the number matrix.
        )
        # finalize calendar layout configuration to stretch dynamically and provide bottom margins.
        self.cal.pack(fill="both", expand=True, pady=(0, 20))

        # ==================== DEADLINE DISPLAY AREA ====================
        # construct a formal tk.LabelFrame box container to segment assignment search outputs
        deadline_panel = tk.LabelFrame(
            calendar_container, # place the frame component inside primary container.
            text=" Deadlines for Selected Date ", # set the border-embedded descriptive structural string.
            font=("Times New Roman", 12, "bold"), # apply bold font settings to the panel frame title block
            bg="white", # enforce matching background field styles.
            fg="maroon", # highlight the frame outline label with maroon tones.
            padx=15, # apply internal horizontal gutters around chuld items.
            pady=15 # apply internal vertical margins for layout
        )
        # pack the descriptive panel firmly at the base of the viewport layout using side constraints
        deadline_panel.pack(fill="x", side="bottom")
        # initialize a label object intended to communicate the formatted runtime date selection.
        self.date_label = tk.Label(
            deadline_panel, # anchor inside the lower deadline summary label frame
            text="Tap a date to see your deadlines.", # set initial instructional placeholder notification string.
            font=("Times New Roman", 11, "bold"), # define typography styles
            bg="white", # match internal workspace background
            fg="black", # use dark presentation values for optimal contrast metrics.
            justify="left" # align text blocks.
        )
        # render the date label component flush to the left boundary utilizing west - anchored constraints.
        self.date_label.pack(anchor="w")
        # Line 71: Initialize a detailed text presentation label to render parsed database string outputs.
        self.details_label = tk.Label(
            deadline_panel, # Nest the string placeholder item inside the summary pane
            text="No date selected yet.", # Initialize the element using temporary italicized text values
            font=("Times New Roman", 11, "italic"), # Apply structural italic font styling to signal standby status
            bg="white", # Ensure flat monochromatic design cohesion
            fg="gray", # Differentiate placeholder content states via muted gray fill
            justify="left" # Ensure multi-line output lists match structural alignment laws
        )
        # Map the data label component into place with an overhead vertical separation buffer
        self.details_label.pack(anchor="w", pady=(5, 0))

        # Event Binding
        # Map a systematic observer listener hooking virtual calendar interactions to processing methods
        self.cal.bind("<<CalendarSelected>>", self.on_date_select)
    # Structural event-driven callback routine executed on detection of interactive user date selections
    def on_date_select(self,_event):
        # Capture the raw primitive date string output currently calculated by the calendar view
        selected_date = self.cal.get_date()

        # Convert date for MySQL query
        # Parse and serialize the raw string into an ISO standard database format pattern (YYYY-MM-DD)
        mysql_date = datetime.strptime(selected_date, "%m/%d/%y").strftime("%Y-%m-%d")

        #  Format date for displaying in the GUI
        # Process and transform the value into a formal, localized human-readable format pattern
        pretty_date = datetime.strptime(selected_date,"%m/%d/%y").strftime("%B %d, %Y")
        # Update the interactive display configuration of the header view label component dynamically
        self.date_label.config(text=f"Selected Date: {pretty_date}")

        # Retrieve assignments from the database
        try:
            # Query the relational backend module utilizing the serialized storage date values
            assignments = get_assignments_by_date(mysql_date)

        # Show database errors without crashing the program
        except Exception as e:
            # Redirect structural backend crash notifications onto the visual status component field
            self.details_label.config(
                text=f"Database Error:\n{e}"
            )
            # Terminate method operations cleanly to avoid executing subsequent layout refresh tasks
            return

        # Display assignments for the selected date
        if assignments:
            # Clear previous transaction output cache strings before refreshing interface frames
            display_text = ""
            # Run an iterative data sequence tracking individual dictionary items continuously
            for task in assignments:
                display_text += (
                    f"Title     : {task['title']}\n"
                    f"Subject   : {task['subject']}\n"
                    f"Status    : {task['status']}\n"
                    f"Reminder  : {task['reminder_type']}\n"
                )

                # Display notes if available
                # Check if supplementary string notes are configured within the specific object array
                if task["notes"]:
                    # Chain the text data attributes to the string record block if present
                    display_text += f"Notes     : {task['notes']}\n"
                # Print explicit punctuation markers to structure clean horizontal boundaries between cards
                display_text += "\n" + "_" * 35 + "\n\n"
            # Push the complete assignment text log block directly onto the presentation label
            self.details_label.config(text=display_text)

         # No assignments found for the selected date
        # Fallback execution path chosen when matching array sets return zero records
        else:
            # Update the lower label grid text component to verify clear open task schedules
            self.details_label.config(text="No assignments scheduled for this date.")
