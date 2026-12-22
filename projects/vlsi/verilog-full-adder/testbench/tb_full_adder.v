module tb_full_adder;
  reg a,b,cin;
  wire sum,carry;
  full_adder dut(a,b,cin,sum,carry);
  integer i, expected;
  initial begin
    for(i=0;i<8;i=i+1) begin
      {a,b,cin}=i[2:0]; #1; expected=a+b+cin;
      if({carry,sum}!==expected[1:0]) $fatal(1,"adder mismatch for %b%b%b",a,b,cin);
    end
    $display("PASS: all full-adder combinations"); $finish;
  end
endmodule
