class DogInterpreter:
    def __init__(self):
        self.vars = {}
        self.in_if_block = False
        self.in_else_block = False
        self.if_condition_ok = False

    def get_val(self, token):
        token = token.strip()
        if token in self.vars:
            return self.vars[token]
        try:
            return int(token)
        except ValueError:
            pass
        try:
            return float(token)
        except ValueError:
            pass
        return token

    def eval_expr(self, text):
        text = text.strip()
        if ">" in text:
            left, right = text.split(">", 1)
            return self.get_val(left) > self.get_val(right)
        if "<" in text:
            left, right = text.split("<", 1)
            return self.get_val(left) < self.get_val(right)
        if "==" in text:
            left, right = text.split("==", 1)
            return self.get_val(left) == self.get_val(right)
        return self.get_val(text)

    def run(self, code_text):
        lines = code_text.splitlines()
        for line in lines:
            line = line.strip()
            if not line or line.startswith("#"):
                continue

            # 如果 （支持带那么）
            if line.startswith("如果 "):
                cond_text = line.removeprefix("如果 ").strip()
                # 删掉行里的“那么”
                cond_text = cond_text.replace("那么", "").strip()
                self.if_condition_ok = bool(self.eval_expr(cond_text))
                self.in_if_block = True
                self.in_else_block = False
                continue

            # 否则
            if line == "否则":
                self.in_if_block = False
                self.in_else_block = True
                continue

            # 结束如果
            if line == "结束如果":
                self.in_if_block = False
                self.in_else_block = False
                continue

            # 过滤：条件对才进if块；条件错才进else块
            skip = False
            if self.in_if_block and not self.if_condition_ok:
                skip = True
            if self.in_else_block and self.if_condition_ok:
                skip = True
            if skip:
                continue

            if line.startswith("变量 "):
                rest = line.removeprefix("变量 ").strip()
                name, value_str = rest.split("=",1)
                name = name.strip()
                val = self.get_val(value_str)
                self.vars[name] = val
                continue

            if line.startswith("打印 "):
                content = line.removeprefix("打印 ").strip()
                if content.startswith('"') and content.endswith('"'):
                    out = content[1:-1]
                else:
                    out = self.get_val(content)
                print(out)
                continue
