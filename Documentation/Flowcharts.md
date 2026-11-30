# Flowchart Collection

The flowcharts below are written in Mermaid and can be viewed in GitHub's Markdown preview.

## 1. Add Student
```mermaid
flowchart TD
 A([Start]) --> B[/Enter student details/]
 B --> C{Required fields valid?}
 C -- No --> D[Display validation message]
 D --> B
 C -- Yes --> E{Roll number exists?}
 E -- Yes --> F[Display duplicate message]
 F --> Z([End])
 E -- No --> G[/Enter subject count and marks/]
 G --> G1[/Enter subject name and mark/]
 G1 --> H{Unique subject and mark within 0–100?}
 H -- No --> I[Ask for subject name and mark again]
 I --> G1
 H -- Yes --> J[/Enter attendance percentage/]
 J --> K{Attendance within 0–100?}
 K -- No --> J
 K -- Yes --> L[Add student to records]
 L --> M[Display success message]
 M --> Z
```

## 2. Search Student
```mermaid
flowchart TD
 A([Start]) --> B[/Enter roll number/]
 B --> C[Check stored student records]
 C --> D{Matching roll number found?}
 D -- Yes --> E[Display student details]
 D -- No --> F[Display not found message]
 E --> G([End])
 F --> G
```

## 3. Grade Calculation
```mermaid
flowchart TD
 A([Start]) --> B[/Input average mark/]
 B --> C{Average >= 90?}
 C -- Yes --> D[Grade A+]
 C -- No --> E{Average >= 80?}
 E -- Yes --> F[Grade A]
 E -- No --> G{Average >= 70?}
 G -- Yes --> H[Grade B]
 G -- No --> I{Average >= 60?}
 I -- Yes --> J[Grade C]
 I -- No --> K{Average >= 50?}
 K -- Yes --> L[Grade D]
 K -- No --> M[Grade F]
 D --> N[Display grade]
 F --> N
 H --> N
 J --> N
 L --> N
 M --> N
 N --> O([End])
```

## 4. Display Menu
```mermaid
flowchart TD
 A([Start]) --> B[Display menu]
 B --> C[/Input choice/]
 C --> D{Choice?}
 D -- 1 --> E[Add student]
 D -- 2 --> F[Display records]
 D -- 3 --> G[Search student]
 D -- 4 --> H[Calculate average and grade]
 D -- 5 --> I[Exit system]
 D -- Other --> J[Display invalid choice]
 E --> B
 F --> B
 G --> B
 H --> B
 J --> B
 I --> K([End])
```

## 5. Exit System
```mermaid
flowchart TD
 A([Exit selected]) --> B[Display exit message]
 B --> C[Stop menu loop]
 C --> D([End])
```

## 6. Calculate Average
```mermaid
flowchart TD
 A([Start]) --> B[Set total = 0]
 B --> C[Add each mark to total]
 C --> D[Count number of marks]
 D --> E{Count greater than 0?}
 E -- No --> F[Display error]
 E -- Yes --> G[Average = total / count]
 F --> H([End])
 G --> H
```

## 7. Display Student Records
```mermaid
flowchart TD
 A([Start]) --> B{Records list empty?}
 B -- Yes --> C[Display no records message]
 B -- No --> D[Read each student record]
 D --> E[Calculate average and grade]
 E --> F[Display student details]
 F --> G{More records?}
 G -- Yes --> D
 G -- No --> H([End])
 C --> H
```
