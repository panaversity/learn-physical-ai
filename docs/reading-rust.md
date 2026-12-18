# Reading Rust (and a little C)

Claude writes the board's code; you read it, test it and defend it. This page teaches you to **read** Rust well enough to do that, in about two hours, using the flour store's own code. You won't learn to write Rust from memory here, and you don't need to. Why Rust at all? The README's [Why Rust on the board](../README.md#the-languages-claude-writes-for-you) gives the eight reasons, and each part below shows one of them in the code.

Read it before Step 00's check 5. Some parts end with a **Try it**: a small change you make, run with `cargo test` and undo, because reading sticks when you break something and watch the compiler or a test catch it. The Try it tasks need your own rules crate, so come back to them in step 3, when it has its limits and tests.

> 🧭 Ask Claude to explain any line you can't read, but write your own answer first and ask Claude to check it, the way Step 00's check 5 does.

## 1. Functions and types

```rust
pub fn vent_should_open(temp_c: f32, limit_c: f32) -> bool {
    temp_c > limit_c
}
```

- `fn` starts a function; `pub` means other modules may call it.
- Each input has a name and a type: `temp_c: f32` is a 32-bit decimal number. Other types you'll see: `u8`, `u16`, `u32` (whole numbers, never negative), `i32` (whole numbers that can be negative), `bool`, `String` and `&str` (text).
- `-> bool` is what it returns. The last line without a semicolon **is** the return value.

**Try it:** in your rules crate, change a `>` to `>=` in a limit check and run `cargo test`. Which test fails, and why? Undo it.

## 2. Variables: `let` and `mut`

```rust
let limit_c = 35.0;          // can't change
let mut open_count = 0;      // can change
open_count += 1;
```

A variable can't change unless it says `mut`. When you review Claude's code, every `mut` is a place where state changes: look there first.

## 3. Structs and enums: the shapes of the data

```rust
pub struct Reading {
    pub temp_c: f32,
    pub humidity_pct: f32,
    pub taken_at_ms: u64,
}

pub enum VentCommand {
    Open,
    Close,
    SetAngle(u8),            // a variant can carry a value
}
```

- A **struct** groups named fields: one reading has all three.
- An **enum** is one of a fixed list of choices. `VentCommand` is exactly one of `Open`, `Close` or `SetAngle(n)`, and nothing else. This is how Rust makes an unsafe command impossible to write: if a choice isn't in the enum, no code can send it.

## 4. `match`: every case, or it won't compile

```rust
match cmd {
    VentCommand::Close if temp_c > 37.0 => Err("vent must stay open above 37.0 C"),
    VentCommand::SetAngle(a) if a > 90 => Err("angle above 90"),
    other => Ok(other),
}
```

- `match` checks the value against each pattern in order and runs the first that fits.
- `if` after a pattern is a **guard**: the case fits only if the condition holds too.
- The compiler refuses a `match` that misses a case, so adding a new command forces every `match` to say what happens to it.

**Try it:** add a variant `Wobble` to `VentCommand` and run `cargo build`. Read the error: it lists every `match` that doesn't handle it. Undo it.

## 5. `Option` and `Result`: no hidden nulls, no hidden errors

```rust
fn latest(readings: &[Reading]) -> Option<&Reading> { readings.last() }

fn decide(temp_c: f32, cmd: VentCommand) -> Result<VentCommand, &'static str> { /* ... */ }
```

- `Option<T>` is either `Some(value)` or `None`. There is no null: the code must say what happens when there's no reading.
- `Result<T, E>` is either `Ok(value)` or `Err(reason)`. A refusal is a value the caller must handle, not a crash.
- `?` at the end of a call means "if this is an `Err` (or `None`), stop here and pass it up". So `let r = read_sensor()?;` either gets the reading or returns the error.
- `.unwrap()` means "crash if this is `None` or `Err`". On a board that must keep the store safe, **an `unwrap()` outside a test is something to question in review**.

## 6. Borrowing: `&` and `&mut`

```rust
fn average(readings: &[Reading]) -> f32 { /* reads, can't change */ }
fn clear(buffer: &mut Vec<Reading>) { buffer.clear(); }
```

- `&x` lends a value to read. `&mut x` lends it to change, and while it is lent that way, nothing else may touch it.
- This rule is how Rust refuses data races at compile time: the sensor task and the network task can't both change the same buffer.
- You mostly need to read it: `&` means "looks", `&mut` means "changes".

## 7. Methods and traits

```rust
impl Reading {
    pub fn is_stale(&self, now_ms: u64, max_age_ms: u64) -> bool {
        now_ms.saturating_sub(self.taken_at_ms) > max_age_ms
    }
}

pub trait Sensor {
    fn read(&mut self) -> Result<Reading, SensorError>;
}
```

- `impl Reading { ... }` adds methods; `&self` is the reading the method was called on (`r.is_stale(now, 180_000)`).
- A **trait** is a contract: any type that implements `Sensor` has a `read`. That is how one rules crate runs on the laptop board, the ESP32-S3 and the Pico 2 W: each board layer implements the same traits.

## 8. Modules, crates and `use`

```rust
use rules::actuators::VentCommand;
mod selftest;
```

- A **crate** is a package (`rules` is yours); a **module** is a file or folder inside it.
- `use` brings a name into scope. Reading the `use` lines at the top of a file tells you what it depends on, which is how the work-checker spots hardware imports in the rules crate.

## 9. Tests

```rust
#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn refuses_close_above_37() {
        assert!(decide(37.4, VentCommand::Close).is_err());
    }
}
```

- `#[test]` marks a test; `cargo test` runs them all on your laptop, with no hardware.
- `assert!` and `assert_eq!` fail the test if the condition is false.
- A test's name should say the rule in plain words. Reading the test names is the fastest way to learn what a crate promises.

**Try it:** write the name of one test you think is missing, then ask Claude to write it and show it failing before the code changes.

## 10. `unsafe` and talking to C

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/diagram-rust-and-c-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../assets/diagram-rust-and-c-light.png">
  <img src="../assets/diagram-rust-and-c-light.png" alt="Rust and C, both ways. C code, a sensor driver or vendor SDK, is called from Rust through bindgen inside one unsafe module that checks what C returns. The rules crate is safe Rust with no hardware, tested with cargo test. cbindgen writes rules.h so a C test or C SDK can call check_vent_command.">
</picture>

```rust
unsafe extern "C" { fn dht22_read(pin: u8, out: *mut f32) -> i32; }

let mut t = 0.0f32;
let rc = unsafe { dht22_read(4, &mut t) };   // the compiler can't check C, so this is marked
```

- `unsafe` marks code whose safety the compiler can't prove, usually a call into C. The bootcamp's rail: keep `unsafe` in one small module and check what the C function promises.
- `#[unsafe(no_mangle)] pub extern "C" fn` goes the other way: a Rust function that C can call (step 3's `check_vent_command`). Older code, before Rust's 2024 edition, writes `#[no_mangle]` and a plain `extern "C" { ... }` block; both mean the same.

## 11. Reading a C declaration

C appears in small amounts (steps 2, 3 and 18). You need to read a header (`.h`) line like these:

```c
#include <stdint.h>

/* Returns 0 if the command is allowed, 1 if it is refused. close is 1 for a close command, 0 for open. */
int32_t check_vent_command(float temp_c, int32_t close);

/* Reads the sensor on `pin` into *out. Returns 0 on success, a negative error code on failure. */
int dht22_read(uint8_t pin, float *out);
```

- The type comes **before** the name: `int32_t check_vent_command(...)` returns a 32-bit whole number.
- `uint8_t`, `int32_t`, `float` match Rust's `u8`, `i32`, `f32`.
- `float *out` is a **pointer**: the function writes its answer into memory you give it. C has no `Result`, so it returns a number for success or failure and the comment says which is which. Always read the comment.
- `/* ... */` is a comment; `#include` pulls in another header.

**Try it:** from step 3 on, compare your generated `include/rules.h` with the Rust function it came from, line by line.

## Check yourself

Without AI, write in `NOTES.md`:

1. What does `Option<&Reading>` tell you that a plain `&Reading` wouldn't?
2. Why is an `unwrap()` in board code worth questioning?
3. What does the compiler do if you add a variant to an enum that a `match` doesn't handle?
4. In `int dht22_read(uint8_t pin, float *out)`, where does the temperature end up, and how do you know it worked?

Then ask Claude to check your answers, not to write them.

## Go further

- [The Rust Programming Language](https://doc.rust-lang.org/book/), chapters 3 (common concepts), 4 (ownership), 5 (structs), 6 (enums and `match`), 9 (errors) and 11 (tests)
- [Rust by Example](https://doc.rust-lang.org/rust-by-example/), short runnable examples for each idea above
- [The Rust on ESP Book](https://docs.espressif.com/projects/rust/book/), Rust on Espressif chips
- The functions chapter of [Beej's Guide to C Programming](https://beej.us/guide/bgc/html/split/functions.html), for reading C
- [Rust on the board](rust-on-the-board.md), why this bootcamp chose Rust and what the risks are
