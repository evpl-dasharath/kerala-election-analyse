# UI/Design Transformation Instructions

**Objective:** Refactor the existing "Kerala Elections" web application UI to match the visual identity, color palette, and data visualization style of the provided "BJP Scripts History" infographic.

## 1. Global Visual Identity

The most immediate difference is the atmosphere. The current app feels like a standard admin dashboard. The target image feels like a high-stakes news report.

### A. Color Palette Overhaul

The current Deep Red sidebar and generic white background must be replaced with the target's "Warm News" palette.

- **Background:** Change the main app background from Gray/White to **Warm Cream** (`#FFFBF7` or similar). This gives it a paper/editorial feel.
    
- **Primary Accent (Victory Orange):** Use `#D8521C` (approximate). This replaces the current dashboard red/brown.
    
- **Secondary Accents (Parties):**
    
    - **BJP/NDA:** Bright Orange (`#E86A33`)
        
    - **LDF:** Soft Red (`#EE4B4B`)
        
    - **UDF:** Cornflower Blue (`#4A90E2`)
        
- **Sidebar:** The heavy red sidebar in the current app is too dominant.
    
    - _Instruction:_ Change the sidebar to **Dark Charcoal/Black** or **Clean White** with Orange active states. This allows the data in the center to "pop" like the target image.
        

### B. Typography & Hierarchy

- **Font Family:** Switch to a strong, geometric Sans-Serif (e.g., **Inter**, **Roboto**, or **Public Sans**).
    
- **Headings:** Use **Heavy/Bold weights** (700-800) for numbers and headlines. The target image uses massive font sizes for key metrics (e.g., "48+").
    
- **Labeling:** Use uppercase, tracked-out (letter-spaced) text for small labels (e.g., "TOTAL WARDS", "MAJORITY MARK").
    

## 2. Component-Level Changes

### A. Top Key Performance Indicators (KPIs)

Current State: Text statistics in a white top bar.

Target State: Solid, bold colored blocks.

- **Instruction:** Transform the top stats (Districts, Local Bodies, Wards) into **solid rounded cards**.
    
    - Background: Deep Orange Gradient or Solid `#D8521C`.
        
    - Text: White.
        
    - Layout: Centered big number, small uppercase label below it.
        
    - _Reference:_ See the top row of the target image (48+, 100, 51 boxes).
        

### B. Progress Bars & Comparisons

Current State: Thin, standard HTML progress bars or text percentages.

Target State: "Capsule" style bars.

- **Instruction:**
    
    - Increase the height of progress bars to ~16px-24px.
        
    - **Round the ends** completely (border-radius: 999px).
        
    - Place the label _outside_ the bar on the left, and the value _inside_ or _immediately next to_ the bar.
        
    - Use the "Comparison View" (2020 vs 2025) logic: A simple arrow `→` between two large numbers is cleaner than a complex chart for simple growth stats.
        

### C. The "Timeline" Element

Current State: Missing.

Target State: A horizontal line connecting historical milestones (2005, 2010, 2015, 2020, 2025).

- **Instruction:** Implement a horizontal timeline component for "History" or "Previous Elections" data if available.
    
    - Visuals: A horizontal line with circular nodes. Active/Current node should be solid Orange. Past nodes Grey.
        

## 3. Layout & Structure Refinements

### A. Card Styling (The "Container" Look)

The current app has cards, but they are "flat". The target image uses distinct "Cards" to separate sections.

- **Border Radius:** Increase border radius on all white containers to **16px** or **20px**.
    
- **Shadows:** Use soft, diffused shadows (`box-shadow: 0 4px 20px rgba(0,0,0,0.05)`) to make cards float on the Cream background.
    
- **Spacing:** Increase white space (padding) inside cards. The target image is not crowded; elements have room to breathe.
    

### B. The "Ward-Wise" Matrix (Table)

Current State: A list of items (Attingal, Nedumangad...).

Target State: A compact data matrix.

- **Instruction:** If displaying ward breakdowns (like the "Central Urban", "East Suburban" section in the target):
    
    - Remove standard table borders.
        
    - Use **Zebra Striping** with very faint orange/warm tints (`#FFF3E0` for alternating rows).
        
    - Make column headers Bold and Uppercase.
        

### C. Bottom Info Cards

Current State: N/A (or simple lists).

Target State: Informational cards with distinct headers (e.g., "Nair + OBC", "Anti-LDF").

- **Instruction:** When displaying analysis or text summaries:
    
    - Use a **Border-Top** accent (thick orange line, ~4px) on these cards to tie them to the brand color.
        
    - Keep the content left-aligned.
        

## 4. Implementation Checklist for Developer/Designer

1. **CSS Variable Update:**
    
    ```
    :root {
      --bg-color: #FFFBF7; /* Cream */
      --primary-color: #D8521C; /* Victory Orange */
      --card-radius: 16px;
      --font-heading: 'Inter', sans-serif;
    }
    ```
    
2. **Sidebar Redesign:** Unify the sidebar with the new lighter theme (or go dark contrast), removing the "Old School Red".
    
3. **Chart Library Tuning:** If using Chart.js or Recharts, disable grid lines (`grid: { display: false }`) and set bar border-radius to `20px` to match the "Capsule" look.