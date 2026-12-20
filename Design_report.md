# CSC 3201 – Compiler Construction
## Optimizing Back End and Complete Mini Compiler for the Irrigation Rule Language

- **Student Name:** Muhammad Haseeb Raza
- **Registration Number:** 2412131
- **Programme:** BS Computer Science (Semester 5 | Section A)
- **Submitted To:** Mr. Allam Tunio
- **Submission Date:** 15 December 2026

---

CSC 3201 – COMPILER CONSTRUCTION
ASSIGNMENT 2 (CCP-2)
OPTIMIZING BACK END AND COMPLETE MINI COMPILER FOR THE IRRIGATION RULE LANGUAGE
Submitted To:
Mr. Allam Tunio
Submitted By:
Student Name: Muhammad Haseeb Raza
Registration Number: 2412131
Programme: BS Computer Science
Semester: 5th | Section: A
Course Code: CSC 3201
Course Title: Compiler Construction
Assignment Type: Complex Computing Problem (CCP-2)
Submission Date: 15 December 2026
ABSTRACT AND INTRODUCTION
Abstract
This assignment develops a small compiler for a domain-specific language used to express irrigation rules. Its purpose is to convert readable rules into target instructions without changing the intended decisions or the safe sequence of pump operations.
The design uses a simulated processor named IRR-4 with four general-purpose registers. Its compilation stages cover tokenization, parsing, semantic checks, intermediate representation, basic-block analysis, optimization, register assignment, instruction generation and execution in a simulator.
The report examines constant folding, common subexpression elimination and dead-code elimination. It also explains two ways to assign temporary values to registers: linear scan and graph coloring.
A software simulator is used to run the generated instructions and keep track of sensor inputs and pump commands. The design is illustrated with five sample irrigation programs.
A central design condition is that optimization must retain every required sensor read and preserve the order and meaning of pump actions.

## 1. Introduction

Compiler construction concerns the methods used to translate programs written in a human-readable language into instructions that a machine can execute.
Here, the compiler is intended for a small irrigation-focused language. It lets a user describe control decisions that depend on values reported by field sensors.
For instance, a rule can request pump activation when the measured soil moisture is lower than a chosen limit.
The controller is assumed to operate with constrained resources: four general-purpose registers, limited memory and battery power. Generated code should therefore avoid unnecessary work while still producing the same result as the source rule.

### 1.1 Problem Statement

The system requirement is a compiler that translates irrigation rules into instructions suitable for the proposed target machine.
The compiler must support:
Intermediate code generation.
Basic-block identification.
Control-flow graph construction.
Code optimization.
Register allocation and spilling.
Target instruction generation.
Machine-code simulation.
Pump-action logging.
Performance evaluation.

### 1.2 Project Objectives

Design a target machine with four general-purpose registers.
Generate three-address intermediate code.
Identify basic blocks and construct a control-flow graph.
Implement at least three optimization techniques.
Implement register allocation and spilling.
Develop a target machine simulator.
Evaluate five irrigation programs.
Verify the preservation of pump-action behavior.
SYSTEM ARCHITECTURE AND TARGET MACHINE

## 2. Compiler System Architecture

The compiler is organized as a sequence of familiar compilation stages.
Compiler workflow:
Source Program → Lexical Analysis → Syntax Analysis → Semantic Analysis → Intermediate Code Generation → Optimization → Register Allocation → Target Code Generation → Simulator.

### 2.1 Lexical Analysis

During lexical analysis, the input text is grouped into meaningful tokens such as keywords and identifiers.
Example:
text
READ moisture
Tokens:
READ: Keyword.
moisture: Identifier.

### 2.2 Syntax Analysis

The syntax stage checks that the sequence of tokens follows the language grammar.
Example:
text
READ moisture
IF moisture < 30 THEN
PUMP_ON
ELSE
PUMP_OFF
END
For the example, the parser recognizes the sensor-read command, the conditional test and the two possible pump commands.

### 2.3 Semantic Analysis

Semantic checking verifies that names and expressions are valid and that the requested pump operations are supported.

### 2.4 Intermediate Code Generation

After parsing, the compiler represents the program as three-address instructions for later analysis and translation.

## 3. Target Machine Design

For this design, the irrigation controller is represented by a simple target machine named IRR-4.

### 3.1 Register Architecture

IRR-4 provides four general-purpose registers in total.
Temporary results are kept in registers while space is available. If the live values exceed the register capacity, selected values must be saved to memory; this process is called spilling.

### 3.2 Instruction Set


### 3.3 Addressing Modes

The target machine supports:
Register addressing.
Immediate addressing.
Memory addressing.
Label-based branch addressing.
COST MODEL AND INTERMEDIATE CODE

## 4. Target Machine Instruction Costs

The simulator uses the instruction-cost assumptions listed below.
A sensor read is assigned a relatively high cost in this model because it represents communication with external hardware.
These figures are abstract simulation units; they should not be interpreted as real measurements of energy or battery use.

## 5. Intermediate Representation

The compiler uses three-address code (TAC) as its intermediate form.
Because each TAC statement expresses a small operation, the representation is convenient for analysis, optimization and later code generation.

### 5.1 Example Source Program

text
READ moisture
IF moisture < 30 THEN
PUMP_ON
ELSE
PUMP_OFF
END

### 5.2 Generated Three-Address Code

text
READ moisture
t1 = moisture < 30
IF_FALSE t1 GOTO L1
PUMP_ON
GOTO L2
LABEL L1
PUMP_OFF
LABEL L2
HALT

### 5.3 Advantages of TAC

Simplifies program analysis.
Makes optimization easier.
Separates source-language syntax from target architecture.
Supports temporary variable management.
Helps generate machine instructions.

### 5.4 Instruction Traceability

A useful implementation should retain a link between each generated instruction and the source statement or intermediate operation that produced it.
Such traceability makes it easier to determine which irrigation rule is responsible for a particular target instruction.
FLOW ANALYSIS AND OPTIMIZATION

## 6. Basic Blocks

A basic block is a straight-line group of consecutive instructions that has a single entry and a single exit.
For the sample irrigation program, the blocks are:
B1
text
READ moisture
CMP moisture, 30
JZ L1
B2
text
PUMP_ON
JMP L2
B3
text
PUMP_OFF
B4
text
HALT

### 6.1 Control-Flow Graph

text
+---------+
|   B1    |
| READ    |
| CMP     |
+---------+
/     \
/       \
True       False
/           \
+--------+    +--------+
|   B2   |    |   B3   |
| PUMP_ON|    |PUMP_OFF|
+--------+    +--------+
\           /
\         /
+---------+
|   B4    |
|  HALT   |
+---------+
The graph shows the two possible execution paths.

## 7. Optimization Techniques

Three optimization techniques are considered.

### 7.1 Constant Folding

Constant folding calculates expressions whose operands are already known constants, so the result can be inserted during compilation.
Before:
text
t1 = 10 + 20
t2 = t1 * 2
After:
text
t1 = 30
t2 = 60
Safety note: this transformation is valid only when it preserves the language’s arithmetic behavior. It must not eliminate sensor reads or pump commands.

### 7.2 Common Subexpression Elimination

Common subexpression elimination reuses an earlier result instead of calculating the same expression again, provided its inputs have not changed.
Before:
text
t1 = temperature + 5
t2 = temperature + 5
After:
text
t1 = temperature + 5
t2 = t1
Safety note: reuse is appropriate only for expressions without side effects and with unchanged operands. A sensor read must be treated as a new operation, not as a reusable calculation.

### 7.3 Dead Code Elimination

Dead-code elimination discards calculations whose results are never used, as long as removing them cannot affect observable program behavior.
Before:
text
t1 = 10 + 20
t2 = 30 + 40
PUMP_ON
After:
text
PUMP_ON
Safety note: sensor access and pump commands have observable effects, so they must not be discarded as dead code.
REGISTER ALLOCATION AND CODE GENERATION

## 8. Register Allocation

Since IRR-4 has four general-purpose registers, register allocation decides which temporary values are kept in each register during execution.
Two allocation strategies are studied.

### 8.1 Linear-Scan Allocation

Linear scan processes the live intervals of temporary values and assigns registers as those intervals become active.
Advantages:
Simple implementation.
Fast compilation.
Suitable for small programs.
Disadvantages:
May generate additional spills.
Register allocation may not be optimal.

### 8.2 Graph-Coloring Allocation

Graph coloring first builds an interference graph. An edge connects two values when their live ranges overlap and therefore they cannot share a register.
Registers are assigned using graph coloring.
Advantages:
Can improve register utilization.
Considers relationships between live variables.
Disadvantages:
More complex implementation.
Requires additional analysis.

### 8.3 Comparison


### 8.4 Register Spilling

If every available register is in use, a temporary value can be moved to a memory location.
Example:
text
STORE R2, M0
The value can later be restored:
text
LOAD R2, M0
Spilling makes it possible to handle programs that need more simultaneously live values than the processor can hold in its registers.

## 9. Target Code Generation

In the target-code stage, the intermediate operations are translated into the instruction set supported by IRR-4.
Example TAC:
text
t1 = moisture + 10
Possible target instructions:
text
LOAD R0, moisture
LOADI R1, 10
ADD R2, R0, R1
The output must behave like the source program and must stay within the machine’s limit of four general-purpose registers.
SIMULATOR AND IMPLEMENTATION

## 10. Target Machine Simulator

The simulator models IRR-4 by interpreting the generated instructions and updating its registers, memory and pump-action log.

### 10.1 Simulator Responsibilities

Initialize four registers.
Initialize memory.
Receive sensor inputs.
Execute instructions sequentially.
Handle arithmetic and comparisons.
Execute conditional branches.
Simulate pump activation and deactivation.
Record pump actions.
Count instructions.
Calculate execution costs.
Count sensor reads.

### 10.2 Example Sensor Input

python
sensors = {
"moisture": [20],
"temperature": [35]
}

### 10.3 Example Execution

text
READ moisture
Sensor Value: 20
Condition: moisture < 30
Result: TRUE
PUMP_ON
Pump Status: ON
Execution Completed
Expected action log:
text
PUMP_ON

## 11. Implementation Environment

The implementation uses the following tools.

### 11.1 Project Directory Structure

text
CSC3201/
│
├── compiler.py
├── report.docx
├── README.txt
│
├── programs/
│   ├── test1.ir
│   ├── test2.ir
│   ├── test3.ir
│   ├── test4.ir
│   └── test5.ir
│
└── results/
└── output.txt

### 11.2 Implementation Evidence

Compiler source code in Visual Studio Code
Python compiler execution in terminal
Generated output and simulation results

## 12. Experimental Evaluation

Five example irrigation programs are used to check how the compiler handles different conditions and sensor combinations.

### 12.1 Test P1 – Basic Moisture Control

text
READ moisture
IF moisture < 30 THEN
PUMP_ON
ELSE
PUMP_OFF
END

### 12.2 Test P2 – Temperature Control

text
READ temperature
IF temperature > 35 THEN
PUMP_ON
ELSE
PUMP_OFF
END

### 12.3 Test P3 – Multiple Sensor Conditions

text
READ moisture
READ temperature
IF moisture < 25 THEN
PUMP_ON
ELSE
IF temperature > 40 THEN
PUMP_ON
ELSE
PUMP_OFF
END
END

### 12.4 Test P4 – Nested Conditions

text
READ moisture
READ temperature
IF moisture < 40 THEN
PUMP_ON
ELSE
IF temperature < 20 THEN
PUMP_OFF
ELSE
PUMP_ON
END
END

### 12.5 Test P5 – Arithmetic-Based Decision

text
READ moisture
IF moisture < 50 THEN
PUMP_ON
ELSE
PUMP_OFF
END

### 12.6 Expected Test Results


### 12.7 Performance Evaluation Table

The performance values should be recorded by running the finished compiler; estimates should not be presented as measured results.
SAFETY ANALYSIS AND LIMITATIONS

## 13. Safety Analysis

Safety is essential in an irrigation controller. An incorrect decision may waste water, affect crops or place avoidable strain on the pump and related equipment.
The compiler must preserve:
Sensor-read operations.
Pump-action order.
Conditional execution.
Memory values.
Register values.
Control-flow behavior.

### 13.1 Sensor Read Safety

The design treats each sensor read as an operation with an observable effect.
For example:
text
READ moisture
READ moisture
Both reads must be retained because the sensor may report a different value on a later reading.
It would therefore be incorrect to replace the two operations with one stored reading.

### 13.2 Pump Operation Safety

Pump commands must remain present and in their original execution order; the compiler must not add extra copies either.
Example:
text
PUMP_ON
PUMP_OFF
The original action order must remain unchanged.

### 13.3 Pump-Action Verification

To check that optimization has not changed pump behavior, the simulator compares the action logs from both executions.
python
assert before["actions"] == after["actions"]
A fair comparison requires the optimized and unoptimized runs to use the same sensor input sequence.
The same check should also be carried out with ordinary inputs, threshold-boundary values and sequences in which sensor readings change.

### 13.4 Field Safety

Before connecting the design to real equipment, it should be evaluated in a controlled test setting.
Separate hardware protections are also advisable for cases such as sensor faults, communication loss or an unexpected pump state.

## 14. Limitations

The proposed compiler has several limitations:
It supports a limited irrigation language.
It does not support functions or procedures.
It does not support arrays or complex data structures.
The target machine is simulated.
Instruction costs are assumed.
Actual battery consumption is not measured.
Register allocation requires further implementation and testing.
Hardware faults are not fully modeled.
Formal verification is not included.
Field safety cannot be guaranteed under arbitrary hardware failures.

### 14.1 Consequences of Incorrect Translation

Incorrect machine code may cause:
Unnecessary pump activation.
Failure to activate irrigation.
Excessive water consumption.
Crop damage.
Electrical and mechanical equipment stress.
For these reasons, simulation alone is not enough: controlled testing and independent protective mechanisms are needed before any field use.
CONCLUSION AND REFERENCES

## 15. Conclusion

This assignment has outlined a small compiler design for a language that expresses irrigation control rules.
The design covers source processing, intermediate-code creation, basic-block analysis, optimization, register allocation, target instruction generation and simulation.
The target processor model, IRR-4, is limited to four general-purpose registers.
The optimization discussion covers constant folding, common subexpression elimination and dead-code elimination.
Linear-scan and graph-coloring methods are considered for assigning temporary values to registers.
Five sample programs provide test cases for the design. The simulator can be used to compare instruction totals, modeled execution costs, spills, sensor-read counts and pump-action records.
The key correctness requirement is behavioral preservation: optimization must not alter the decisions expressed by an irrigation rule. In particular, sensor reads must remain distinct and pump commands must retain their intended order.
Overall, the design illustrates how compiler techniques can help use limited embedded-system resources more effectively, provided that program correctness and operational safety remain priorities.
