use std::fs::File;
use std::io::{self, BufRead, BufReader};
use std::path::Path;

struct Tasks {
    direction: String,
    turns: i16,
}

fn part1(tasks: &Vec<Tasks>) -> i16 {
    let mut password = 0;
    let mut dial: i8 = 50;
    for task in tasks {
        let mut counter = 0;
        if task.direction == String::from("L") {
            while counter < task.turns {
                dial = dial - 1;
                if dial == -1 {
                    dial = 99
                }
                counter = counter + 1;
            }
        } else if task.direction == String::from("R") {
            while counter < task.turns {
                dial = dial + 1;
                if dial == 100 {
                    dial = 0
                }
                counter = counter + 1;
            }
        }
        if dial == 0 {
            password = password + 1;
        }
    }
    return password;
}

fn part2(tasks: &Vec<Tasks>) -> i16 {
    let mut password = 0;
    let mut dial: i8 = 50;
    let mut prevdial: i8 = dial;
    for task in tasks {
        let mut counter = 0;
        if task.direction == String::from("L") {
            while counter < task.turns {
                dial = dial - 1;
                if dial == 0 {
                    if prevdial.clone() != 0 {
                        password = password + 1;
                    }
                }
                if dial == -1 {
                    dial = 99
                }
                prevdial = dial;
                counter = counter + 1;
            }
        } else if task.direction == String::from("R") {
            while counter < task.turns {
                dial = dial + 1;
                if dial == 100 {
                    dial = 0;
                    if prevdial.clone() != 0 {
                        password = password + 1;
                    }
                }
                prevdial = dial;
                counter = counter + 1;
            }
        }
        prevdial = dial;
    }
    return password;
}

fn main() -> io::Result<()> {
    let mut operations: Vec<Tasks> = Vec::new();
    // Specify the path to your text file
    let file_path = Path::new("../input.txt");

    // Open the file in read-only mode
    let file = File::open(file_path)?;

    // Create a buffered reader for efficient line-by-line reading
    let reader = BufReader::new(file);

    // Iterate over each line in the file
    for line_result in reader.lines() {
        // Handle potential errors for each line
        let line = line_result?;
        let (direction, turns) = line.split_at(1);
        operations.push(Tasks {
            direction: String::from(direction),
            turns: turns.to_string().parse::<i16>().unwrap(),
        });
    }
    println!("Part1: {}", part1(&operations));
    println!("Part2: {}", part2(&operations));
    Ok(())
}
