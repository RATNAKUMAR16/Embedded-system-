module tb_counter;
  reg clk=0, reset=0, enable=0;
  wire [1:0] count;
  modulo_counter #(.WIDTH(2), .MODULUS(3)) dut(clk,reset,enable,count);
  always #5 clk=~clk;
  initial begin
    reset=1; @(posedge clk); #1; if(count!==0) $fatal(1,"reset failed");
    reset=0; enable=1;
    repeat(4) begin @(posedge clk); #1; end
    if(count!==1) $fatal(1,"wrap failed: %0d",count);
    enable=0; @(posedge clk); #1; if(count!==1) $fatal(1,"enable failed");
    $display("PASS: reset, enable, wrap"); $finish;
  end
endmodule
