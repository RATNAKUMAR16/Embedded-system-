module tb_logic_gates;
  reg a, b;
  wire and_y, or_y, xor_y, nand_y, nor_y, not_a;
  logic_gates dut(a, b, and_y, or_y, xor_y, nand_y, nor_y, not_a);
  integer i;
  initial begin
    for (i = 0; i < 4; i = i + 1) begin
      {a,b} = i[1:0]; #1;
      if (and_y !== (a & b) || or_y !== (a | b) || xor_y !== (a ^ b) || nand_y !== ~(a & b) || nor_y !== ~(a | b) || not_a !== ~a) $fatal(1, "gate mismatch");
    end
    $display("PASS: all two-input combinations");
    $finish;
  end
endmodule
