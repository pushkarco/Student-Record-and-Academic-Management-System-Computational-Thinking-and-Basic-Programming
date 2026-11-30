# Flowchart Collection

The flowcharts below are written in Mermaid and can be viewed in GitHub's Markdown preview.

## 1. Add Student
```mermaid
flowchart TD
 A([Start]) --> B[/Enter roll number, name, department and semester/]
 B --> C{Required details valid?}
 C -- No --> D[Display validation message and re-enter invalid value]
 D --> B
 C -- Yes --> E[/Enter number of subjects/]
 E --> F{Subject count at least 1?}
 F -- No --> E
 F -- Yes --> G[/Enter next subject name and marks/]
 G --> H{Subject name unique and marks from 0 to 100?}
 H -- No --> I[Display validation message and re-enter subject details]
 I --> G
 H -- Yes --> J{More subjects to enter?}
 J -- Yes --> G
 J -- No --> K[/Enter attendance percentage/]
 K --> L{Attendance from 0 to 100?}
 L -- No --> K
 L -- Yes --> M{Roll number already exists?}
 M -- Yes --> N[Display duplicate roll number message]
 M -- No --> O[Add student record to list]
 O --> P[Display success message]
 N --> Q([End])
 P --> Q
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
 B --> C{Average between 0 and 100?}
 C -- No --> D[Display invalid average message]
 D --> O([End])
 C -- Yes --> E{Average >= 90?}
 E -- Yes --> F[Grade A+]
 E -- No --> G{Average >= 80?}
 G -- Yes --> H[Grade A]
 G -- No --> I{Average >= 70?}
 I -- Yes --> J[Grade B]
 I -- No --> K{Average >= 60?}
 K -- Yes --> L[Grade C]
 K -- No --> M{Average >= 50?}
 M -- Yes --> N[Grade D]
 M -- No --> P[Grade F]
 F --> Q[Display grade]
 H --> Q
 J --> Q
 L --> Q
 N --> Q
 P --> Q
 Q --> O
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
 A([Start]) --> B[Set total = 0 and count = 0]
 B --> C{More marks to process?}
 C -- Yes --> D[Add next mark to total]
 D --> E[Increase count by 1]
 E --> C
 C -- No --> F{Count greater than 0?}
 F -- No --> G[Display no marks error]
 F -- Yes --> H[Average = total / count]
 G --> I([End])
 H --> I
```

## 7. Display Student Records
```mermaid
flowchart TD
 A([Start]) --> B{Records list empty?}
 B -- Yes --> C[Display no records message]
 B -- No --> D[Read next student record]
 D --> E[Calculate average and grade]
 E --> F[Display student details]
 F --> G{More records?}
 G -- Yes --> D
 G -- No --> H([End])
 C --> H
```
