const ELEMENTS = [
  ["B", "Bread"],
  ["M", "Meat"],
  ["C", "Cheese"],
  ["T", "Top Bun"],
];

const MEAT_COLOR = '#8a2320';
const MEAT_MID = '#851a17';
const MEAT_DARK = '#690e0c';
const CHEESE_COLOR = '#f0b111';
const CHEESE_MID = '#d49b0b';
const CHEESE_DARK = '#c4900a';
const BREAD_COLOR = '#d9984e';
const BREAD_MID = '#c28948';
const BREAD_DARK = '#a67741';

const TUPLE_NAMES = [
  "zero",
  "single",
  "Double",
  "Triple",
  "Quadruple",
  "Quintuple",
  "Sextuple",
  "Septuple",
  "Octuple",
  "Nonuple",
];

const STACK_TYPES = {
  Bread: "B",
  Meat: "M",
  Cheese: "C",
  Stack: "s",
};

const ntuple = (n) => {
  if (n < 2) return "";
  if (n > 6) return `${n}-tuple`;
  return TUPLE_NAMES[n];
};

const resolveSn = (s, delim = " ") => {
  if (typeof s == "string") return s;
  return s.filter((x) => !!x).join(delim);
};

function sn(stack) {
  return resolveSn(_sn(stack));
}

// Stack name
function _sn(stack) {
  // Truly nothing
  if (stack.length == 0) return [];
  // one thing = it
  if (stack.length == 1) {
    return ELEMENTS.find((el) => el[0] == stack)[1];
  }
  // BB = nothing burger
  if (stack == "BB") return ["Nothing Burger"];
  // BnMB = n hamburger
  if (stack.match(/^B(M+)B$/)) {
    const tuple = stack.length - 2;
    return [ntuple(tuple), "Hamburger"];
  }
  // B(nMC)B or B(nCM)B = n cheeseburger
  if (stack.match(/^B((MC|CM)+)B$/)) {
    const tuple = (stack.length - 2) / 2;
    return [ntuple(tuple), "Cheeseburger"];
  }
  // Repetition
  const repeatMatch = stack.match(/^(.+?)\1+$/);
  if (repeatMatch) {
    const inner = repeatMatch[1];
    const tuple = stack.length / inner.length;
    return [ntuple(tuple), sn(inner)];
  }
  // Decker Sandwich
  const deckerMatch = stack.match(/^(B(.+?))\1+B$/);
  if (deckerMatch) {
    const inner = deckerMatch[2];
    const tuple = (stack.length - 1) / (inner.length + 1);
    return [ntuple(tuple), "Decker", sn(inner), "Sandwich"];
  }
  // Sandwich
  const sandwichMatch = stack.match(/^B(.*)B$/);
  if (sandwichMatch) {
    const contents = sandwichMatch[1];
    return [sn(contents), "Sandwich"];
  }
  // Otherwise-cases
  // If a sandwich exists: do A on B sandwich on C
  const whateverMatch = stack.match(/^([^B]*?)B([^B]*?)B(.*)$/);
  if (whateverMatch) {
    const bot = whateverMatch[1];
    const sw = whateverMatch[2];
    const top = whateverMatch[3];
    return [resolveSn([sn(top), sn(`B${sw}B`), sn(bot)], " on ")];
  }
  // Literally just gibberish
  const last = stack.slice(-1);
  const rest = stack.slice(0, -1);
  return [sn(last), "on", sn(rest)];
}

function sammyName(stack) {
  // Top bun is just bread;
  return sn(stack.replace("T", "B"));
}

const test = (str) => {
  console.log(`${str} => ${resolveSn(sn(str))}`);
};

const cases = [
  "BMB",
  "BMMB",
  "BB",
  "BBMBBMBB",
  "BBMMBB",
  "BCMB",
  "BMCB",
  "BMCMCB",
  "BMCCMB",
  "BCMCB",
  "BBBB",
  "BMBMB",
  "BMMMBMMMB",
  "BMBMBMBMB",
  "BCMBCMBCMB",
  "BCMCCBCMCBC",
  "BBBBBBBBBBBBBBBBB",
  "BMMMMBMMMMBMMBMBMBMMBM",
  "MMMM",
];

let Buttons = [];

function mouseInBounds(position, size) {
  return Math.hypot(mouseX - position[0], mouseY - position[1]) < size / 2;
}

class Button {
  constructor(
    text,
    position,
    size,
    baseColor,
    hoverColor,
    clickColor,
    onClick,
  ) {
    this.text = text;
    this.position = position;
    this.size = size;
    this.onClick = onClick;
    this.baseColor = baseColor;
    this.hoverColor = hoverColor;
    this.clickColor = clickColor;
    this._isPressed = false;
  }

  render() {
    this.checkPressed();
    if (this._isPressed) {
      fill(this.clickColor);
    } else if (mouseInBounds(this.position, this.size * 2)) {
      fill(this.hoverColor);
    } else {
      fill(this.baseColor);
    }
    circle(this.position[0], this.position[1], this.size * 2);
    fill(0);
    textAlign(CENTER, CENTER);
    text(this.text, this.position[0], this.position[1]);
  }

  checkPressed() {
    if (mouseIsPressed && mouseInBounds(this.position, this.size)) {
      if (!this._isPressed) this.onClick(this.text);
      this._isPressed = true;
    } else {
      this._isPressed = false;
    }
  }
}

let stack = [];

function setup() {
  createCanvas(400, 400);
  cases.forEach((x) => test(x));

  // horizontally arrange buttons
  Buttons.push(
    new Button("BREAD", [60, 350], 32, BREAD_COLOR, BREAD_MID, BREAD_DARK, () => {
      console.log("B");
      stack.push("B");
    }),
  );
  Buttons.push(
    new Button("MEAT", [130, 350], 32, MEAT_COLOR, MEAT_MID, MEAT_DARK, () => {
      console.log("M");
      stack.push("M");
    }),
  );
  Buttons.push(
    new Button("CHEESE", [200, 350], 32, CHEESE_COLOR, CHEESE_MID, CHEESE_DARK, () => {
      console.log("C");
      stack.push("C");
    }),
  );
  Buttons.push(
    new Button("CLEAR", [270, 350], 32, "white", "lightgray", "gray", () => {
      console.log("R");
      stack = [];
      let stackPos = STACK_ORIGIN[1];
    }),
  );
  Buttons.push(
    new Button("COPY", [340, 350], 32, "white", "lightgray", "gray", () => {
      // copy the stack name to clipboard
      navigator.clipboard.writeText(resolveSn(sn(stack.join(""))));
      alert("Copied to clipboard: " + resolveSn(sn(stack.join(""))));
    }),
  );
}

const STACK_ORIGIN = [200, 300];
let stackPos = STACK_ORIGIN[1];

function drawBread(index) {
  fill(BREAD_COLOR);
  ellipse(STACK_ORIGIN[0], stackPos, 120, 30);
  stackPos -= 12;
}

function drawMeat(index) {
  fill(MEAT_COLOR);
  ellipse(STACK_ORIGIN[0], stackPos, 120, 30);
  stackPos -= 12;
}

function drawCheese(index) {
  fill(CHEESE_COLOR);
  ellipse(STACK_ORIGIN[0], stackPos, 120, 30);
  stackPos -= 12;
}


function renderStack() {
  stackPos = STACK_ORIGIN[1];
  stack.forEach((item) => {
    if (item === "B") drawBread(item);
    if (item === "M") drawMeat(item);
    if (item === "C") drawCheese(item);
  });
}

function draw() {
  background(220);
  Buttons.forEach((button) => button.render());
  textAlign(LEFT, TOP);
  text("Stack: " + stack.join(""), 10, 10);
  text(resolveSn(sn(stack.join(""))), 10, 30, 390);

  renderStack();
}
